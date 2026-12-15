# Documentation Blueprint V6 — Maintenance and Evolution

Stages A through E cover identity, delivery scope, the release lifecycle, the project registry, contracts, local documentation validation, and project bootstrap. This V6 master is active in the distributor working tree. V5 remains the latest published release.

The reference examples include [Pattern A with separate repositories](example/pattern-a-multi-repo/README.md), [Pattern B with MVPs](example/pattern-b-monorepo/README.md), [Pattern C without MVPs](example/pattern-c-monolith/README.md), [distributed specification boundaries](example/distributed-specification-boundaries/README.md), and a [domain-distributed workspace](example/workspace-domain-distributed/README.md).

## Identity and references

An entity keeps its ID when its filename, path, feature membership, or owner changes. The unique key inside a project is `(namespace, ID)`. Use a local ID within its own namespace and `namespace::ID` across namespaces. Specification and execution boundaries use stable namespaces independent of their directory and repository paths.

Number new entities from `001` through `999`, followed by `1000` and beyond. Use the following prefixes for their respective types.

| Type | ID examples |
| --- | --- |
| Business objective, product capability, feature | `BO-001`, `PC-001`, `F-002` |
| Functional requirement, user story, verification criterion | `FR-004`, `US-003`, `VC-001` |
| BRD, PRD, FRD, MVP | `BRD-001`, `PRD-001`, `FRD-001`, `MVP-002` |
| Database Schema, External API Contract | `DBS-001`, `EAC-001` |

Singleton documents can retain IDs such as `FEATURE-CATALOGUE`, `USER-STORIES`, `ARCHITECTURE`, and `TECHNICAL-STANDARDS`. Preserve pre-existing V5 IDs in their original namespaces. For example, `catalog::FR-002-03` and `catalog::FR-004` can coexist. Apply the new numbering rules to newly allocated IDs. When requirements are split or replaced, record links from the original ID to its successors and keep historical approvals resolvable.

## Artifact ownership and templates

### Feature Catalogue

The Catalogue owns each feature's stable ID, current definition version, and version history. Retain old definitions or links to their pinned revisions while a scope or release still uses them. A definition version represents the expected behavior. Editing FRD wording or restoring already-approved behavior with a patch can leave the feature version unchanged. A scope adopts a new feature version through an explicit revision. Historical scopes retain their selected versions.

Record each feature's target boundary versions against the delivery scope that owns them. A feature can have different targets in parallel scopes. If a Catalogue row repeats a target, it must equal the target on its delivery scope for the same boundary. The row only lists boundaries relevant to that feature.

| Feature | Definition version | Scope | Target boundary versions |
| --- | --- | --- | --- |
| `catalog::F-002` | `v1.0` | `catalog::MVP-001` | `backend:1.0.0` |
| `catalog::F-002` | `v1.1` | `catalog::MVP-002` | `backend:1.2.0` |

### Functional Requirements Document

An FRD owns requirements and behavior for a long-lived capability or product. Use frontmatter with `document_id`, `document_type: frd`, `document_version`, `blueprint_version`, `namespace`, and a `scope` with kind `capability` or `product` and the corresponding ID. Within it, identify each feature and definition version, then give each requirement a stable ID and expected behavior. Document the exceptions and state transitions needed to verify behavior.

One FRD may serve several MVPs, and one MVP may select features explained by several FRDs. In direct delivery mode, product scope can likewise select features from multiple FRDs. Requirement and feature IDs remain independent of MVP IDs. See the [Catalog FRD](example/pattern-b-monorepo/docs/frd/catalog.md) for a legacy requirement and a new requirement in the same document.

### MVP and direct product scope

For an MVP use a document with its ID, namespace, lifecycle state, increment goal, feature selections, and delivery targets. In collapsed mode put the same selection and target fields under a product delivery scope, such as the [Pattern C PRD](example/pattern-c-monolith/docs/02_PRD.md).

```yaml
target_versions:
  backend: "1.0.0"
  frontend: "1.0.0"
features:
  - id: "catalog::F-002"
    version: "v1.0"
    requirements: ["catalog::FR-002-03"]
```

Select the exact definition version from the Catalogue. For partial delivery, explicitly list the included requirement IDs. At approval, materialize the exact requirements in scope, including for whole-feature delivery. For each selected feature record the relevant FRD references as repository ID, full Git commit SHA, path at that revision, and qualified IDs of the selected requirements. Record required criterion IDs for each selected requirement. Each requirement must resolve within the pinned feature and FRD. A move of the active FRD leaves the Git reference intact. If behavioral scope or required criteria change, retain the old approval and approve the new selection explicitly.

The [approved multi-feature MVP](example/pattern-b-monorepo/docs/mvp/MVP-001.md) shows the same shape in full, including two FRDs and a historical Git baseline. A [planned MVP](example/pattern-b-monorepo/docs/mvp/MVP-002.md) shows an explicit selection of a later version of a feature defined in the same active FRD.

### User Stories and criterion ownership

A User Story records its stable ID, actor, expected outcome, and the requirement IDs it elaborates. A verification criterion can link directly to a requirement or through a User Story. To establish implementation ownership, link the criterion to the delivery scope and requirement. Each executable requirement has exactly one active owning boundary in that scope. Different requirements within the same scope may have different owners. A historical owner remains part of the record after transfer. See the [Pattern B stories](example/pattern-b-monorepo/docs/06_User_Stories.md) and boundary roadmaps.

### Technical Standards and version meanings

Technical Standards document the project's chosen version formats, bump rules, and prerelease conventions. Distinguish the feature definition version, FRD document version, scope's boundary target, individual build version, and actual release version. The scope owns its target. In projects using prereleases, changes such as `1.2.0-beta.1` to `1.2.0-beta.2` create different build identities under the same stable target. Retarget a scope explicitly and retain the identities of earlier builds. See the [Pattern B Technical Standards](example/pattern-b-monorepo/docs/08_Technical_Standards.md) for a concrete policy.

## Maintenance, release, and deployment

### Plan work against a supported baseline

Development scope, supported releases, and installed state can coexist. Record maintenance in the owning boundary's ROADMAP under an independent delivery scope. Include the work ID, target version, owning boundary, supported source scope or release, and applicable criteria. The source scope can be a completed MVP or a product delivery without MVPs. Preserve its approval and released status. When a patch only restores approved behavior, retain the selected feature definition and FRD revision. A substantive scope change needs a new approval. A technical upgrade can use a work ID and technical criteria with no new feature selection.

A roadmap can show a historical planning snapshot if it labels when it was captured. Determine the current work state from the linked implementation and release records. See the [backend ROADMAP](example/pattern-b-monorepo/apps/backend/ROADMAP.md) for a production patch planned while the next beta is being tested on staging.

### Report status from the record that establishes it

| Status | Evidence required |
| --- | --- |
| Approved | The delivery approval pins applicable feature versions, requirements, and criteria. |
| Implemented | The work record identifies the implementation and candidate build. |
| Verified | Every mandatory criterion in scope has applicable passing test evidence. Record the tested build and, where relevant, its boundary combination, schema, and configuration. |
| Released | A boundary Changelog entry identifies the actual version and build, their baseline, the change, and the evidence used to authorize release. |
| Deployed | An environment deployment event identifies the build or combination that was applied. |

An executable approved requirement must map to a required criterion. Missing or inapplicable evidence leaves it unverified. Applicable evidence with a failed mandatory criterion gives a failed result. A criterion or requirement outside the delivery scope carries no obligation for that delivery. A completed initial scope requires evidence for all of its mandatory criteria across participating boundaries. A later maintenance scope evaluates its own criteria against the baseline it supports.

### Record the release baseline in the Changelog

A release record can link existing approval, build, and test records. Record the boundary, actual version, immutable build identity, scope, and summary of changes. Preserve the feature version and historical specification reference for each applicable requirement. A historical reference contains the repository ID, full Git commit SHA, path at that commit, and requirement ID. Include relevant contract revisions when the release relies on a contract. Use the linked verification record to identify the evidence for each mandatory criterion and the tested combination when verification spans boundaries. See the [backend Changelog](example/pattern-b-monorepo/apps/backend/CHANGELOG.md) and [verification records](example/pattern-b-monorepo/docs/VERIFICATION.md).

### Track installed state independently

Append a deployment event to the target environment's history after a change is applied. Record the actual build combination and any schema or configuration revisions that determine compatibility. A release entry by itself leaves installed state unchanged. A partial rollout, or a schema or configuration change with the same build IDs, can leave an installed combination unverified. Determine its status using evidence applicable to that exact state.

Record rollback as a new deployment event that points to the restored state. Reuse earlier evidence only if it applies to the builds and compatibility conditions actually restored. Preserve prior deployment events and Changelog entries. See the [Pattern B deployment history](example/pattern-b-monorepo/docs/DEPLOYMENTS.md) for a partial rollout, configuration drift, and rollback, and the [Pattern C history](example/pattern-c-monolith/docs/DEPLOYMENTS.md) for direct product delivery.

## Registry and official contracts

### Hybrid project registry

Put `METADATA.md` at the project root or at the specification repository root in a multi-repo project. YAML frontmatter is the active registry. Include `blueprint_version`, `schema_version`, `project_id`, the adoption choices, `spec_repository`, `repositories`, `documents`, and `execution_boundaries`. Scope lookup to the same project. Map registered repository IDs to local checkout locations when resolving a reference. An unavailable checkout makes a cross-repo check incomplete. A nonexistent file in an available checkout is a broken reference.

| Entry | Required fields |
| --- | --- |
| Adoption | `kind` is `greenfield` or `brownfield`. `mvp_mode` is `enabled` or `collapsed`. `topology` is `monolith`, `monorepo`, or `multi_repo`. |
| Repository | Stable `id`. `spec_repository` identifies one entry. |
| Document | `namespace`, `id`, `type`, `document_version` as a string, `repository`, and repository-relative `path`. |
| Execution boundary | `id`, `repository`, repository-relative `path`, `type`, and `deployable` as a boolean. |

The Markdown summary shows the adoption choices, registered boundaries, and the ID, version, and location of the principal documents. Match each registered Markdown document's identity and version to its frontmatter. For registered native SQL and OpenAPI files, the registry supplies identity and document revision. Architecture owns boundary responsibilities and interactions. Sources such as `references/` can support provenance. A reader must be able to resolve the normative requirement and contract within the registered project artifacts. See the [monorepo registry](example/pattern-b-monorepo/METADATA.md) and [monolith registry](example/pattern-c-monolith/METADATA.md).

### Database Schema and External API Contract

Register a Database Schema as `database_schema` and an External API Contract as `external_api_contract`. Give each an owner and local revision. Preserve metadata needed to identify the source and the subset the project consumes. SQL or OpenAPI files may be the authoritative payload for these contracts. Keep source and owner notes in the native artifact or its registered documentation when the native format needs them.

In an FRD, associate each contract use with the requirement, qualified artifact ID, local revision, and the SQL object or API operation it depends on. For a Database Schema record consumed columns, types, and relevant constraints. For an External API Contract record the operation and data shape the project expects. A provider label can remain the same while the payload changes. Record the applicable evidence with its source, date, and environment. A passing mock is evidence about the fixture; provider compatibility still needs applicable provider evidence. Reuse a prior provider result only when the local revision, operation, integration circumstances, and project validity policy still match.

Follow the [Catalog FRD](example/pattern-b-monorepo/docs/frd/catalog.md) to the registered [shared view](example/pattern-b-monorepo/docs/contracts/catalog-category.sql) and [supplier API](example/pattern-b-monorepo/docs/contracts/supplier-category.yaml). The [Architecture](example/pattern-b-monorepo/docs/07_Architecture.md) explains which boundaries own and consume them.

### Active and historical resolution

Locate current documents by qualified ID through the active registry. A path move updates the registry and navigation summary while retaining the document ID. Historical approvals and release FRD references continue to use the recorded repository, commit, path at that commit, and requirement ID. For a native contract, resolve the release's exact recorded revision from a Git reference or retained immutable release content. Keep that historical reference with its release and verify its identity before use.

In the Catalog example, the active FRD moved to `docs/frd/catalog.md`. The [backend release baseline](example/pattern-b-monorepo/apps/backend/CHANGELOG.md) still opens the original FRD path at its Git commit. The new V6 contract files have no release commit yet. The simulated release records therefore identify preserved revision-1 fixture files by repository-relative path, local revision, and SHA-256 of the retained bytes. The active registry points to revision 2.

## Local documentation validation

The optional [Python validator](scripts/validate_blueprint.py) reads root `METADATA.md`. Copy it with its [PyYAML dependency declaration](scripts/requirements-validator.txt). Run the following from the project root.

```console
python -m pip install -r scripts/requirements-validator.txt
python scripts/validate_blueprint.py METADATA.md
```

The validator resolves `spec_repository` relative to the metadata file and reads other declared checkouts supplied with repeatable `--checkout REPOSITORY=PATH` arguments. For example, the Pattern B monorepo uses the distributor checkout for imported Git history. From the distributor root, run `python scripts/validate_blueprint.py example/pattern-b-monorepo/METADATA.md --checkout documentation-blueprint=.`.

| Exit code | Meaning |
| --- | --- |
| `0` | Local structure and recorded references are valid. |
| `1` | An invalid field, record, or reference was found. |
| `2` | Bootstrap metadata is empty or a required checkout is unavailable. |

Use the `ID / Version / Document` and `Boundary / Type / Location` tables in the Markdown summary. Same-repository links use relative paths. A cross-repo reference uses `repository:path`. Place non-normative sources in a Sources, Provenance, or Evidence section. The validator discovers Markdown artifacts with document identity frontmatter in the active checkout and native SQL or OpenAPI under `contracts/`. The active-artifact scan excludes `archive/`, `history/`, and `references/`.

For ownership, use `requirement_owner` for the active assignment and `historical_owner` for an earlier owner retained in the roadmap. Scope ownership by delivery and requirement. Freeze the required criteria per selected requirement in the approval. A planned whole-feature selection can omit the subset until approval materializes it.

The validator checks declaration types, registry consistency, applicable Git pins, recorded evidence links, and target versions. Database column types and runtime behavior are verified through the project's database and test evidence. Provider compatibility and deployed state use their own evidence.

## Initialize project documentation

Run the optional [initializer](scripts/init_blueprint.py) with Python from the destination project root. It uses the standard library. With no arguments, it chooses greenfield adoption, collapsed MVP mode, and monolith topology. The initializer uses the distributor's master by default. Supply `--blueprint PATH` to use an explicit copy or `--interactive` to prompt for unspecified adoption choices.

```console
python <distribution>/scripts/init_blueprint.py --adoption brownfield --mvp-mode enabled --topology monorepo
```

Bootstrap creates `docs/00_Documentation_Blueprint.md`, an empty root `METADATA.md`, and `docs/README.md` with the adoption choices and a link to metadata. Fill the registry and applicable artifacts before running the readiness check. The validator reports the empty bootstrap as incomplete.

Repeat `--roadmap DIRECTORY` for each chosen workspace or execution boundary. Use `--roadmap .` for the workspace root. Use `--agents` to append one managed navigation block to root `AGENTS.md`. Each run checks destinations before creating files. It skips existing documents, roadmap files, and the existing managed block. The block can be added to an existing AGENTS file while preserving its instructions.

```console
python <distribution>/scripts/init_blueprint.py --topology monorepo --roadmap apps/backend --roadmap apps/frontend --agents
```

For Pattern A, run the initializer at the specification repository root with `--topology multi_repo`. Copy the following roadmap skeleton into each execution repository that needs it. The specification repository holds the single master and metadata file. The initializer rejects destinations outside the selected root or within a nested Git repository.

```markdown
# Execution roadmap

| Criterion | Scope | Requirement | Role |
| --- | --- | --- | --- |
```
