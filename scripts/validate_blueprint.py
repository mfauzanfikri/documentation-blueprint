"""Validate local V6 documentation and recorded references."""

import argparse
from collections import defaultdict
from hashlib import sha256
import os
from pathlib import Path, PureWindowsPath
import re
import subprocess
import sys

try:
    import yaml
except ImportError:
    sys.exit("Install the validator dependency with pip -r requirements-validator.txt.")


DOCUMENT_TYPES = {
    "brd", "prd", "feature_catalogue", "frd", "mvp", "user_stories",
    "architecture", "technical_standards", "decision_log", "database_schema",
    "external_api_contract", "roadmap", "changelog", "verification", "deployment_history",
}
SUMMARY_TYPES = DOCUMENT_TYPES - {"decision_log", "roadmap", "changelog", "verification", "deployment_history"}
BOUNDARY_TYPES = {"service", "application", "monolith", "package", "library", "infrastructure"}
EXCLUDED = {"archive", "history", "references"}
REQUIREMENT = r"^####\s+([A-Z][A-Z0-9-]+):"
FEATURE_SECTION = r"^###[ \t]+Feature:[ \t]+(\S+)[^\n]*\n(.*?)(?=^#{1,3}[ \t]|\Z)"


class Invalid(ValueError):
    pass


class UniqueLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        mapping = {}
        for key_node, value_node in node.value:
            key = self.construct_object(key_node, deep=deep)
            if not isinstance(key, str) or key in mapping:
                raise yaml.constructor.ConstructorError(
                    None, None, f"non-string or duplicate key {key!r}", key_node.start_mark
                )
            mapping[key] = self.construct_object(value_node, deep=deep)
        return mapping


def require(condition, field, value):
    if not condition:
        raise Invalid(f"{field}: {value}")


def mapping(value, field):
    require(isinstance(value, dict), field, f"expected mapping, got {value!r}")
    return value


def sequence(value, field):
    require(isinstance(value, list), field, f"expected list, got {value!r}")
    return value


def text_field(obj, key, field):
    value = obj.get(key)
    require(isinstance(value, str) and bool(value.strip()), f"{field}.{key}",
            f"expected non-empty string, got {value!r}")
    return value


def enum(obj, key, allowed, field):
    value = text_field(obj, key, field)
    require(value in allowed, f"{field}.{key}", f"{value!r} is not among {', '.join(sorted(allowed))}")
    return value


def read_yaml(value, field):
    try:
        return mapping(yaml.load(value, Loader=UniqueLoader), field)
    except yaml.YAMLError as exc:
        raise Invalid(f"{field}: {exc}") from exc


def frontmatter(text, field):
    lines = text.splitlines()
    require(lines and lines[0] == "---" and "---" in lines[1:], field, "missing YAML frontmatter")
    end = lines.index("---", 1)
    return read_yaml("\n".join(lines[1:end]), field), "\n".join(lines[end + 1:])


def yaml_blocks(body, path):
    combined = {}
    for block in re.findall(r"^\x60{3}yaml\s*\n(.*?)^\x60{3}\s*$", body, re.M | re.S):
        data = read_yaml(block, path)
        require(not combined.keys() & data.keys(), path, "duplicate field across YAML blocks")
        combined.update(data)
    return combined


def table(body, headers):
    active = False
    for line in body.splitlines():
        if not line.startswith("|"):
            active = False
            continue
        cells = [cell.strip().strip(chr(96)) for cell in line.strip("|").split("|")]
        if cells == headers:
            active = True
        elif active and any(re.search(r"\w", cell) for cell in cells):
            yield cells


def qualified(entry):
    return f"{entry['namespace']}::{entry['id']}"


def scoped_id(identifier, namespace):
    return f"{namespace}::{identifier}" if namespace and "::" not in identifier else identifier


def unique(entries, key, field):
    result = {}
    for entry in entries:
        identity = key(entry)
        require(identity not in result, field, f"duplicate entry {identity!r}")
        result[identity] = entry
    return result


def relative_path(value, field):
    path = Path(value)
    windows = PureWindowsPath(value)
    require(not path.is_absolute() and not windows.drive and not windows.root
            and ".." not in path.parts and "\\" not in value, field, f"invalid repository-relative path {value!r}")
    return path


class Project:
    def __init__(self, metadata, supplied_checkouts):
        self.metadata = metadata
        self.registry, self.summary = frontmatter(metadata.read_text(encoding="utf-8-sig"), metadata)
        self.incomplete = set()
        self.artifacts = {}
        for key, version in [("blueprint_version", 6), ("schema_version", 1)]:
            value = self.registry.get(key)
            require(type(value) is int and value == version, f"{metadata}.{key}", f"expected {version}, got {value!r}")
        text_field(self.registry, "project_id", metadata)
        adoption = mapping(self.registry.get("adoption"), "adoption")
        self.mode = enum(adoption, "mvp_mode", {"enabled", "collapsed"}, "adoption")
        for key, allowed in [("kind", {"greenfield", "brownfield"}),
                             ("topology", {"monolith", "monorepo", "multi_repo"})]:
            enum(adoption, key, allowed, "adoption")
        for value in adoption.values():
            if isinstance(value, str):
                require(re.search(rf"\b{re.escape(value)}\b", self.summary), metadata,
                        f"Markdown summary missing adoption value {value!r}")

        def records(key, required_fields):
            values = sequence(self.registry.get(key), f"{metadata}.{key}")
            for index, entry in enumerate(values):
                field = f"{metadata}.{key}[{index}]"
                mapping(entry, field)
                for name in required_fields:
                    text_field(entry, name, field)
            return values

        self.repositories = unique(records("repositories", ["id"]), lambda e: e["id"], "repositories")
        self.spec_repository = text_field(self.registry, "spec_repository", metadata)
        require(self.spec_repository in self.repositories, metadata, "spec_repository must be registered")
        self.checkouts = {self.spec_repository: metadata.parent}
        for repo, path in supplied_checkouts:
            require(repo in self.repositories and repo not in self.checkouts,
                    "--checkout", f"unknown or already mapped repository {repo!r}")
            self.checkouts[repo] = path
        self.documents = unique(records("documents", ["namespace", "id", "type", "document_version",
                                                       "repository", "path"]), qualified, "documents")
        require(self.documents, metadata, "documents must contain active artifacts")
        self.boundaries = unique(records("execution_boundaries", ["id", "type", "repository", "path"]),
                                 lambda e: e["id"], "execution_boundaries")

    def checkout(self, repo, field):
        require(repo in self.repositories, field, f"undeclared repository {repo!r}")
        path = self.checkouts.get(repo)
        if path is None or not path.is_dir():
            self.incomplete.add(f"checkout unavailable for {repo!r}, needed by {field}")
            return None
        return path

    def location(self, repo, raw_path, field, directory=False, historical=False):
        relative = relative_path(raw_path, field)
        excluded = {"references"} if historical else EXCLUDED
        require(not any(part.lower() in excluded for part in relative.parts),
                field, f"non-authoritative path {raw_path!r}")
        root = self.checkout(repo, field)
        if root is None:
            return None
        path = (root / relative).resolve()
        require(path.is_relative_to(root.resolve()) and (path.is_dir() if directory else path.is_file()),
                field, f"missing or outside {repo} checkout: {raw_path!r}")
        return path

    def summary_matches(self, entry, display):
        link = re.fullmatch(r"\[[^\]]*\]\(([^)]+)\)", display)
        local = link.group(1) if link and entry["repository"] == self.spec_repository else None
        return display == f"{entry['repository']}:{entry['path']}" or local == entry["path"]

    def read_artifacts(self):
        doc_summary = unique(table(self.summary, ["ID", "Version", "Document"]), lambda row: row[0],
                             "Markdown document summary")
        boundary_summary = unique(table(self.summary, ["Boundary", "Type", "Location"]), lambda row: row[0],
                                  "Markdown boundary summary")
        require(not doc_summary.keys() - self.documents.keys(), self.metadata, "unknown document in Markdown summary")
        require(boundary_summary.keys() == self.boundaries.keys(), self.metadata, "Markdown boundary IDs differ")
        scans = {self.metadata.parent / "docs", self.metadata.parent}
        for key, entry in self.boundaries.items():
            enum(entry, "type", BOUNDARY_TYPES, key)
            require(type(entry.get("deployable")) is bool, key, "deployable must be a boolean")
            row = boundary_summary[key]
            require(len(row) == 3 and row[1] == entry["type"] and self.summary_matches(entry, row[2]),
                    self.metadata, f"Markdown boundary summary mismatch for {key}")
            path = self.location(entry["repository"], entry["path"], key, directory=True)
            if path is not None:
                scans.add(path)

        paths = set()
        for key, entry in self.documents.items():
            kind = enum(entry, "type", DOCUMENT_TYPES, key)
            require(not (kind == "mvp" and self.mode == "collapsed"), key, "MVP is invalid in collapsed mode")
            if key in doc_summary or kind in SUMMARY_TYPES:
                row = doc_summary.get(key, [])
                require(len(row) == 3 and row[1] == entry["document_version"] and self.summary_matches(entry, row[2]),
                        self.metadata, f"Markdown document summary mismatch for {key}")
            path = self.location(entry["repository"], entry["path"], key)
            if path is None:
                continue
            if entry["repository"] != self.spec_repository:
                scans.add(self.checkouts[entry["repository"]])
            require(path not in paths, key, f"duplicate document path {path}")
            paths.add(path)
            is_native = kind in {"database_schema", "external_api_contract"} and path.suffix != ".md"
            if is_native:
                allowed = {".sql"} if kind == "database_schema" else {".yaml", ".yml", ".json"}
                require(path.suffix in allowed, path, f"unsupported native {kind} format")
                content = path.read_text(encoding="utf-8-sig")
                if kind == "external_api_contract":
                    data = read_yaml(content, path)
                    require(mapping(data.get("info"), path).get("version") == entry["document_version"],
                            path, f"OpenAPI info.version must match {entry['document_version']!r}")
                self.artifacts[key] = (path, {}, content)
                continue
            require(path.suffix == ".md", path, f"{kind} needs Markdown frontmatter")
            meta, body = frontmatter(path.read_text(encoding="utf-8-sig"), path)
            for key_name, expected in [
                ("document_id", entry["id"]), ("namespace", entry["namespace"]),
                ("document_type", kind), ("document_version", entry["document_version"]),
                ("blueprint_version", 6),
            ]:
                require(meta.get(key_name) == expected and type(meta[key_name]) is type(expected),
                        f"{path}.{key_name}", f"expected {expected!r}, got {meta.get(key_name)!r}")
            if kind == "frd":
                enum(mapping(meta.get("scope"), f"{path}.scope"), "kind", {"product", "capability"}, path)
                text_field(meta["scope"], "id", path)
            if kind == "mvp":
                enum(meta, "status", {"planned", "in_progress", "released", "cancelled"}, path)
            self.links(path, body, entry["repository"])
            self.artifacts[key] = (path, meta, body)

        for start in scans:
            if not start.is_dir():
                continue
            for folder, dirs, files in os.walk(start):
                dirs[:] = [name for name in dirs if not name.startswith(".") and name.lower() not in EXCLUDED]
                for name in files:
                    path = Path(folder, name)
                    if path.resolve() in paths or path.is_symlink():
                        continue
                    if path.suffix == ".md":
                        with path.open(encoding="utf-8-sig") as stream:
                            official = stream.readline().strip() == "---" and re.search(
                                r"(?m)^document_(?:id|type):", stream.read().split("\n---", 1)[0]
                            )
                    else:
                        official = "contracts" in path.parts and path.suffix in {".sql", ".yaml", ".yml", ".json"}
                    require(not official, path, "official artifact is missing from the registry")

    def links(self, path, body, repo):
        # Ordinary inline Markdown links express normative references outside provenance sections.
        fenced, provenance_level = False, None
        for line in body.splitlines():
            if line.lstrip().startswith((chr(96) * 3, "~~~")):
                fenced = not fenced
            if fenced:
                continue
            heading = re.match(r"^(#{1,6})\s+(.*)", line)
            if heading:
                level = len(heading[1])
                if provenance_level is not None and level <= provenance_level:
                    provenance_level = None
                if heading[2].strip().lower() in {"sources", "provenance", "evidence", "sources and provenance"}:
                    provenance_level = level
            if provenance_level is not None:
                continue
            for _, target in re.findall(r"(!?)\[[^\]]*\]\(([^)]+)\)", line):
                target = target.split("#", 1)[0]
                if not target:
                    continue
                prefix, separator, suffix = target.partition(":")
                if separator and prefix in self.repositories:
                    self.location(prefix, suffix, f"{path} link {target!r}")
                    continue
                require(not separator and not target.startswith(("/", "\\")), path,
                        f"external normative link {target!r}")
                root = self.checkouts[repo].resolve()
                destination = (path.parent / target).resolve()
                require(destination.is_relative_to(root) and destination.exists()
                        and not ({part.lower() for part in destination.relative_to(root).parts} & EXCLUDED),
                        path, f"broken or non-authoritative normative link {target!r}")

    def historical_text(self, ref, field):
        repo = text_field(ref, "repository", field)
        sha = text_field(ref, "commit", field)
        path = text_field(ref, "path", field)
        require(re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", sha), field, f"expected full commit SHA, got {sha!r}")
        resolved = relative_path(path, field)
        require(not set(resolved.parts) & {"references", "archive"}, field, f"non-authoritative Git path {path!r}")
        root = self.checkout(repo, field)
        if root is None:
            return None
        try:
            return subprocess.check_output(
                ["git", "-C", str(root), "show", f"{sha}:{path}"],
                stderr=subprocess.DEVNULL, encoding="utf-8",
                env=dict(os.environ, GIT_NO_LAZY_FETCH="1"),
            )
        except (OSError, subprocess.CalledProcessError) as exc:
            raise Invalid(f"{field}: cannot resolve {repo} {sha}:{path}") from exc

    def verify_frd(self, ref, feature_id, requirements, field):
        historical = self.historical_text(ref, field)
        if historical is None:
            return
        meta, body = frontmatter(historical, field)
        require(meta.get("document_id") == ref["id"].rsplit("::", 1)[-1], field, "pinned FRD identity mismatch")
        namespace = meta.get("namespace") or ref["id"].rpartition("::")[0]
        feature = scoped_id(feature_id, namespace)
        ids = {
            identifier
            for heading, section in re.findall(FEATURE_SECTION, body, re.M | re.S)
            if scoped_id(heading.strip(chr(96)), namespace) == feature
            for identifier in re.findall(REQUIREMENT, section, re.M)
        }
        for req in requirements:
            require(req.rsplit("::", 1)[-1] in ids, field,
                    f"pinned requirement {req!r} not found under feature {feature!r}")

    def verify_contract(self, reference, content, kind, field):
        if kind == "database_schema":
            text_field(reference, "object", field)
            columns = mapping(reference.get("columns"), field)
            require(columns and all(isinstance(value, str) and value.strip() for value in columns.values()),
                    field, "database contract reference needs named columns and types")
        elif content is not None:
            data = read_yaml(content, field)
            operation = text_field(reference, "operation", field)
            paths = mapping(data.get("paths"), field)
            operations = {method.get("operationId") for group in paths.values() if isinstance(group, dict)
                          for method in group.values() if isinstance(method, dict)
                          and isinstance(method.get("operationId"), str)}
            require(operation in operations, field, f"missing OpenAPI operation {operation!r}")

    def validate_contracts(self, active_requirements):
        for key, (path, meta, _) in self.artifacts.items():
            kind = self.documents[key]["type"]
            if kind != "frd":
                continue
            for ref in sequence(meta.get("contract_references", []), path):
                ref = mapping(ref, path)
                req = text_field(ref, "requirement", path)
                require(req in active_requirements and active_requirements[req] == key, path,
                        f"contract reference has unknown local requirement {req!r}")
                identifier = text_field(ref, "artifact", path)
                revision = text_field(ref, "revision", path)
                entry = self.documents.get(identifier)
                require(entry and entry["type"] in {"database_schema", "external_api_contract"}
                        and entry["document_version"] == revision, path,
                        f"unknown active contract or revision {identifier!r} {revision!r}")
                artifact = self.artifacts.get(identifier)
                content = artifact[2] if artifact else None
                if artifact and artifact[0].suffix == ".md" and entry["type"] == "external_api_contract":
                    content = yaml.safe_dump(yaml_blocks(content, artifact[0]))
                self.verify_contract(ref, content, entry["type"], path)

    def validate_history(self, ref, field):
        identifier = text_field(ref, "id", field)
        revision = text_field(ref, "revision", field)
        if "commit" in ref:
            content = self.historical_text(ref, field)
        else:
            digest = text_field(ref, "sha256", field)
            path = self.location(text_field(ref, "repository", field), text_field(ref, "path", field),
                                 field, historical=True)
            if path is None:
                return
            data = path.read_bytes()
            require(sha256(data).hexdigest() == digest, field, f"contract digest mismatch for {identifier} {revision}")
            content = data.decode("utf-8-sig")
        if content is None:
            return
        kind = "external_api_contract" if "operation" in ref else "database_schema"
        if kind == "external_api_contract":
            info = mapping(read_yaml(content, field).get("info"), field)
            require(info.get("version") == revision, field, f"historical API revision {revision!r} does not match")
        self.verify_contract(ref, content, kind, field)

    def validate_lifecycle(self):
        requirements = {}
        stories = {}
        scopes, owners, approvals, maintenance = {}, defaultdict(set), {}, {}
        approved_pins = {}
        closed = set()
        declared_releases = set()
        releases, evidence, catalogue = [], [], []
        for key, (path, meta, body) in self.artifacts.items():
            kind = self.documents[key]["type"]
            if kind == "frd":
                for identifier in re.findall(REQUIREMENT, body, re.M):
                    req = f"{meta['namespace']}::{identifier}"
                    require(req not in requirements, path, f"duplicate requirement {req}")
                    requirements[req] = key
            elif kind == "user_stories":
                for row in table(body, ["Story", "Actor and outcome", "Requirement"]):
                    require(len(row) == 3 and row[0], path, f"invalid user story row {row!r}")
                    story = scoped_id(row[0], meta["namespace"])
                    require(story not in stories, path, f"duplicate User Story {story}, first registered in {stories.get(story)}")
                    stories[story] = path
            elif kind in {"mvp", "prd"} and "target_versions" in meta:
                approval = meta.get("approval")
                scope = (text_field(mapping(approval, path), "scope", path) if approval is not None
                         else key)
                selections = list(self.selections(meta, path))
                require(scope not in scopes, path, f"duplicate delivery scope {scope}")
                if kind == "mvp":
                    require(scope == key, path, f"approval scope must match MVP {key}")
                    if meta["status"] in {"released", "cancelled"}:
                        closed.add(scope)
                    if meta["status"] == "released":
                        declared_releases.add(scope)
                if approval is not None:
                    approvals[scope], approved_pins[scope] = self.approval_criteria(approval, selections, path)
                    selections = [(feature, version, ids or
                                   [req for req, pin in approved_pins[scope].items()
                                    if pin[:2] == (feature, version)])
                                  for feature, version, ids in selections]
                scopes[scope] = (path, self.targets(meta["target_versions"], path), selections)
            elif kind == "roadmap":
                boundary = meta["namespace"]
                require(boundary in self.boundaries, path, f"unknown boundary {boundary!r}")
                for row in table(body, ["Criterion", "Scope", "Requirement", "Role"]):
                    require(len(row) == 4, path, f"invalid ownership row {row!r}")
                    criterion, scope, requirement, role = row
                    require(criterion.startswith(f"{boundary}::") and
                            role in {"requirement_owner", "supporting_boundary", "evidence_source", "historical_owner"},
                            path, f"invalid criterion ownership {row!r}")
                    if role == "requirement_owner":
                        owners[scope, requirement].add(boundary)
                for work in sequence(yaml_blocks(body, path).get("work", []), path):
                    work = mapping(work, path)
                    scope = text_field(work, "scope", path)
                    source = text_field(work, "source_scope", path)
                    require(scope != source and scope not in scopes, path, f"maintenance must have an independent scope: {scope!r}")
                    target = text_field(work, "target_version", path)
                    hotfix = enum(work, "kind", {"hotfix", "technical_upgrade"}, path) == "hotfix"
                    enum(work, "state", {"planned", "in_progress", "released", "cancelled"}, path)
                    criterion = text_field(work, "id", path)
                    require(criterion.startswith(f"{boundary}::"), path, f"work criterion outside boundary: {criterion!r}")
                    selections = []
                    if hotfix:
                        req = text_field(work, "requirement", path)
                        selections.append((text_field(work, "feature", path), text_field(work, "feature_version", path), [req]))
                        owners[scope, req].add(boundary)
                    else:
                        require(work.get("requirements", []) == [], path, "technical upgrade has a functional scope")
                    scopes[scope] = (path, {boundary: target}, selections)
                    approvals[scope] = {criterion}
                    maintenance[scope] = source
            elif kind == "feature_catalogue":
                catalogue.append((path, body))
            elif kind == "changelog":
                document = yaml_blocks(body, path)
                releases.extend((path, meta["namespace"], item) for item in
                                sequence(document.get("releases", []), f"{path}.releases"))
            elif kind == "verification":
                evidence.extend(sequence(yaml_blocks(body, path).get("evidence", []), f"{path}.evidence"))

        self.validate_contracts(requirements)
        # Cross-artifact completeness depends on all active artifact checkouts being available.
        if self.documents.keys() != self.artifacts.keys():
            return
        for scope, source in maintenance.items():
            require(source in scopes, scopes[scope][0], f"{scope} has unknown source scope {source!r}")
        for scope, (path, _, selections) in scopes.items():
            for _, _, ids in selections:
                for req in ids:
                    if req not in requirements and scope in closed and scope in approvals:
                        # Historical pins supplied the requirement for a closed delivery.
                        continue
                    require(req in requirements, path, f"{scope}: unknown active requirement {req!r}")
                    matches = owners[scope, req]
                    require(len(matches) == 1, path,
                            f"{scope} {req} requires one active owner, found {sorted(matches)!r}")
        for path, body in catalogue:
            for row in table(body, ["Feature", "Definition", "Delivery scope", "Target versions"]):
                require(len(row) == 4, path, f"invalid target row {row!r}")
                feature, version, scope, targets = row
                require(scope in scopes, path, f"unknown target scope {scope!r}")
                _, expected, selections = scopes[scope]
                require(any((key, rev) == (feature, version) for key, rev, _ in selections), path,
                        f"feature version {feature} {version} is outside {scope}")
                for target in targets.split(","):
                    boundary, separator, version = target.strip().partition(":")
                    require(bool(separator) and expected.get(boundary) == version, path,
                            f"target mismatch for {scope} {boundary}: {version!r}, expected {expected.get(boundary)!r}")
        self.validate_releases(releases, evidence, scopes, approvals, maintenance, declared_releases, approved_pins)

    def targets(self, values, field):
        values = mapping(values, field)
        for boundary, version in values.items():
            require(boundary in self.boundaries and isinstance(version, str) and bool(version.strip()),
                    field, f"invalid target {boundary!r}: {version!r}")
        return values

    def selections(self, scope, field):
        for feature in sequence(scope.get("features"), field):
            feature = mapping(feature, field)
            ids = sequence(feature.get("requirements", []), field)
            require(all(isinstance(req, str) for req in ids), field, "requirements must contain IDs")
            yield text_field(feature, "id", field), text_field(feature, "version", field), ids

    def approval_criteria(self, approval, selections, field):
        criteria = set()
        expected = {(feature, version): set(ids) for feature, version, ids in selections}
        actual = defaultdict(set)
        pins = {}
        for feature in sequence(approval.get("features"), field):
            feature = mapping(feature, field)
            identifier = text_field(feature, "id", field)
            version = text_field(feature, "version", field)
            for ref in sequence(feature.get("frds"), field):
                ref = mapping(ref, field)
                text_field(ref, "id", field)
                chosen = {}
                for req in sequence(ref.get("requirements"), field):
                    req = mapping(req, field)
                    chosen[text_field(req, "id", field)] = text_field_list(req, "required_criteria", field)
                self.verify_frd(ref, identifier, chosen, field)
                for req in chosen:
                    require(req not in pins, field, f"requirement appears twice in approval: {req}")
                    pins[req] = (identifier, version, *[ref[key] for key in ("id", "repository", "commit", "path")])
                    actual[identifier, version].add(req)
                criteria.update(criterion for required in chosen.values() for criterion in required)
        require(actual.keys() == expected.keys() and all(not ids or actual[key] == ids for key, ids in expected.items()),
                field, "approval feature versions or requirements differ from delivery scope")
        return criteria, pins

    def validate_releases(self, releases, evidence, scopes, approvals, maintenance, declared_releases, approved_pins):
        evidence = unique([mapping(item, "evidence") for item in evidence],
                          lambda item: text_field(item, "id", "evidence"), "evidence")
        covered, release_ids = defaultdict(set), set()
        for path, boundary, item in releases:
            item = mapping(item, path)
            scope = text_field(item, "scope", path)
            build = text_field(item, "build", path)
            version = text_field(item, "version", path)
            text_field(item, "change", path)
            require(scope in scopes and scope in approvals, path, f"unknown or unapproved release scope {scope!r}")
            source = text_field(item, "approval_scope", path)
            require(source == maintenance.get(scope, scope) and source in approvals, path,
                    f"incorrect source approval {source!r} for {scope}")
            require((boundary, version) not in release_ids, path, f"duplicate release {boundary}:{version}")
            release_ids.add((boundary, version))
            for feature in sequence(item.get("features", []), path):
                feature = mapping(feature, path)
                ref = mapping(feature.get("frd"), path)
                requirement = text_field(ref, "requirement", path)
                pin = (text_field(feature, "id", path), text_field(feature, "version", path),
                       *[text_field(ref, key, path) for key in ("id", "repository", "commit", "path")])
                require(pin == approved_pins.get(source, {}).get(requirement), path,
                        f"release pin for {requirement!r} differs from source approval {source}")
            for ref in sequence(item.get("contracts", []), path):
                self.validate_history(mapping(ref, path), path)
            for link in sequence(item.get("verification"), path):
                link = mapping(link, path)
                criterion = text_field(link, "criterion", path)
                evidence_id = text_field(link, "evidence", path)
                record = evidence.get(evidence_id, {})
                state = mapping(record.get("state", {}), path)
                require(mapping(record.get("checks", {}), path).get(criterion) == "pass"
                        and mapping(state.get("builds", {}), path).get(boundary) == build, path,
                        f"{scope} {criterion} has no passing evidence for {build}: {evidence_id}")
                covered[scope].add(criterion)
        for scope, passed in covered.items():
            require(approvals[scope] <= passed, scopes[scope][0],
                    f"release {scope} missing mandatory criteria: {sorted(approvals[scope] - passed)}")
        for path, _, item in releases:
            require(item["scope"] in covered, path, f"release {item['scope']} has no passing evidence")
        for scope in declared_releases:
            require(scope in covered, scopes[scope][0], f"released scope {scope} is missing a Changelog record")

    def validate(self):
        self.read_artifacts()
        self.validate_lifecycle()


def text_field_list(obj, key, field):
    values = sequence(obj.get(key), f"{field}.{key}")
    require(values and all(isinstance(value, str) and value.strip() for value in values),
            f"{field}.{key}", f"expected non-empty list of IDs, got {values!r}")
    return values


def checkout_arg(value):
    repo, separator, directory = value.partition("=")
    if not separator or not repo or not directory:
        raise argparse.ArgumentTypeError("expected REPOSITORY=PATH")
    return repo, Path(directory).resolve()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("metadata", type=Path, help="Root METADATA.md")
    parser.add_argument("--checkout", action="append", type=checkout_arg, default=[], metavar="REPOSITORY=PATH")
    args = parser.parse_args()
    path = args.metadata.resolve()
    try:
        if not path.read_text(encoding="utf-8-sig").strip():
            print(f"INCOMPLETE {path}: bootstrap metadata is empty")
            return 2
        project = Project(path, args.checkout)
        project.validate()
    except (Invalid, OSError, UnicodeError) as exc:
        print(f"INVALID {path}: {exc}", file=sys.stderr)
        return 1
    if project.incomplete:
        for message in sorted(project.incomplete):
            print(f"INCOMPLETE {path}: {message}")
        return 2
    print(f"VALID {path}: local documentation structure and recorded references")
    return 0


if __name__ == "__main__":
    sys.exit(main())
