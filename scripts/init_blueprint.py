"""Bootstrap V6 documentation in the current project root."""

import argparse
from pathlib import Path, PureWindowsPath
import shutil
import sys
from tempfile import NamedTemporaryFile


MASTER_NAME = "00_Documentation_Blueprint.md"
CHOICES = {
    "adoption": ("greenfield", "brownfield"),
    "mvp_mode": ("collapsed", "enabled"),
    "topology": ("monolith", "monorepo", "multi_repo"),
}
ROADMAP = """# Execution roadmap

| Criterion | Scope | Requirement | Role |
| --- | --- | --- | --- |
"""
AGENTS_START = b"<!-- documentation-blueprint:start -->"
AGENTS_END = b"<!-- documentation-blueprint:end -->"
AGENTS_BLOCK = (
    AGENTS_START + b"\n"
    b"## Documentation Blueprint\n\n"
    b"Use the [project documentation map](docs/README.md) and follow the "
    b"[Documentation Blueprint](docs/00_Documentation_Blueprint.md).\n"
    + AGENTS_END + b"\n"
)


def destination(root, relative):
    """Resolve a file destination and reject escapes or non-directory ancestors."""
    windows_path = PureWindowsPath(relative)
    if Path(relative).is_absolute() or windows_path.drive or windows_path.root:
        raise ValueError(f"Expected a project-relative path: {relative}")
    candidate = root / relative
    target = candidate.resolve()
    if not target.is_relative_to(root) or target == root:
        raise ValueError(f"Destination is outside the project root: {relative}")
    path_parts = candidate.relative_to(root).parts + target.relative_to(root).parts
    if candidate.is_symlink() or any(part.lower() == ".git" for part in path_parts):
        raise ValueError(f"Destination is a symlink or Git metadata: {relative}")
    if target.exists() and not target.is_file():
        raise ValueError(f"Destination must be a file: {relative}")
    for parent in target.parents:
        if parent == root:
            break
        if parent.exists() and not parent.is_dir():
            raise ValueError(f"Destination parent is not a directory: {parent}")
        if (parent / ".git").exists():
            raise ValueError(f"Destination belongs to a nested repository: {relative}")
    return target


def adoption_choices(args):
    result = {}
    for field, options in CHOICES.items():
        value = getattr(args, field)
        if args.interactive and value is None:
            label = field.replace("_", " ").capitalize()
            value = input(f"{label} ({'/'.join(options)}) [{options[0]}]: ").strip() or options[0]
            if value not in options:
                raise ValueError(f"Invalid {label.lower()}: {value!r}")
        result[field] = value or options[0]
    return result


def readme(choices):
    return (
        "# Project documentation\n\n"
        "## Adoption choices\n\n"
        f"- Project kind: {choices['adoption']}\n"
        f"- MVP mode: {choices['mvp_mode']}\n"
        f"- Topology: {choices['topology']}\n\n"
        "Complete the [project metadata](../METADATA.md) after adoption.\n"
    ).encode("utf-8")


def agents_content(path):
    current = path.read_bytes() if path.exists() else b""
    starts, ends = current.count(AGENTS_START), current.count(AGENTS_END)
    if starts or ends:
        if starts != 1 or ends != 1 or current.index(AGENTS_END) < current.index(AGENTS_START):
            raise ValueError(f"Invalid managed block in {path}")
        return None
    newline = b"\r\n" if b"\r\n" in current else b"\n"
    separator = b""
    if current and not current.endswith(newline * 2):
        separator = newline if current.endswith(newline) else newline * 2
    return current + separator + AGENTS_BLOCK.replace(b"\n", newline)


def replace_agents(path, content):
    temporary = None
    try:
        with NamedTemporaryFile(dir=path.parent, prefix=".blueprint-agents-", delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(content)
        if path.exists():
            shutil.copymode(path, temporary)
        temporary.replace(path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def initialize(root, args, choices):
    master = destination(root, f"docs/{MASTER_NAME}")
    metadata = destination(root, "METADATA.md")
    documentation = destination(root, "docs/README.md")
    roadmaps = [destination(root, Path(value) / "ROADMAP.md") for value in args.roadmap]
    agents = destination(root, "AGENTS.md") if args.agents else None
    if agents:
        agents_content(agents)

    source = args.blueprint or Path(__file__).resolve().parent.parent / MASTER_NAME
    files = {metadata: b"", documentation: readme(choices)}
    if master.exists():
        print(f"Skipped {master.relative_to(root)}")
    else:
        files[master] = source.read_bytes()
        if not files[master].strip():
            raise ValueError(f"Blueprint source is empty: {source}")
    files.update((path, ROADMAP.encode("utf-8")) for path in roadmaps)

    # Serialize initializer runs so the managed block is appended at most once.
    lock = destination(root, ".blueprint-init.lock")
    try:
        lock.touch(exist_ok=False)
    except FileExistsError as exc:
        raise ValueError(f"Initializer lock already exists: {lock}") from exc
    try:
        for path, content in files.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            try:
                stream = path.open("xb")
            except FileExistsError:
                print(f"Skipped {path.relative_to(root)}")
                continue
            try:
                with stream:
                    stream.write(content)
            except BaseException:
                path.unlink(missing_ok=True)
                raise
            print(f"Created {path.relative_to(root)}")
        if agents:
            content = agents_content(agents)
            if content is not None:
                replace_agents(agents, content)
                print("Updated AGENTS.md")
            else:
                print("Skipped AGENTS.md")
    finally:
        lock.unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for field, options in CHOICES.items():
        parser.add_argument("--" + field.replace("_", "-"), choices=options,
                            help=f"Default: {options[0]}")
    parser.add_argument("--interactive", action="store_true", help="Prompt for unspecified adoption choices")
    parser.add_argument("--blueprint", type=Path, help="Source master file, defaulting to the packaged blueprint")
    parser.add_argument("--roadmap", action="append", default=[], metavar="DIRECTORY",
                        help="Create DIRECTORY/ROADMAP.md, repeatable; use . for a workspace roadmap")
    parser.add_argument("--agents", action="store_true", help="Append the managed navigation block to AGENTS.md")
    args = parser.parse_args()
    try:
        initialize(Path.cwd().resolve(), args, adoption_choices(args))
    except (OSError, ValueError, RuntimeError, EOFError) as exc:
        parser.exit(1, f"ERROR: {exc}\n")


if __name__ == "__main__":
    main()
