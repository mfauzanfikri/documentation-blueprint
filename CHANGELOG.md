# Changelog - Documentation Blueprint Framework

All notable changes to the Documentation Blueprint framework will be documented in this file. This project adheres to the Blueprint Versioning Strategy (Major versions only).

---

## [6] - Unreleased

### Added

- Defined a maintenance workflow that records hotfixes, adjustments, and technical upgrades against supported baselines while preserving delivery approvals. Boundary Changelogs record actual releases, and deployment events record installed versions and rollback.
- Added official Database Schema and External API Contract artifacts. FRDs reference the contract revisions, SQL objects, and API operations used by their requirements.
- Added an optional Python validator for registry metadata, allowed values, ownership, and active and Git-pinned references. Added an optional Python initializer for the master, adoption summary, empty `METADATA.md`, roadmaps, and managed `AGENTS.md` navigation.

### Changed

- Made FRDs long-lived behavior specifications. An MVP or direct product scope can select feature definition versions from the Catalogue and pin requirements across several FRDs.
- Recorded target versions per execution boundary in delivery scopes and the Feature Catalogue. Project standards define their version formats, increment rules, and prerelease conventions.
- Standardized new IDs within namespaces and defined qualified references between artifacts in the same project. The project registry combines a YAML registry with a readable Markdown summary.
- Updated the five reference layouts to V6, including Pattern A across separate repositories and both distributed layouts.
- Archived the Version 5 master and reference examples from tag `v5` under `archive/v5/`.

---

## [5] - 2026-09-09
### Added
- **Feature Catalogue as a first-class product entity** (`03_Feature_Catalogue.md`) serving as the product-wide inventory, stable identity authority (`F-XXX`), history log, and version registry across the entire product lifecycle.
- **Semantic Feature Versioning (`MAJOR.MINOR`)** establishing `MAJOR` versions as the immutable structural traceability target, while `MINOR` versions accommodate backward-compatible refinements and clarifications without churning downstream dependencies.
- **Bounded Delivery Increments via optional MVP artifacts** (`04_MVP.md`) explicitly selecting Feature Major Versions for release scoping.
- **Native Collapsed no-MVP Mode** allowing simple projects to bypass artificial MVP artifacts with zero structural or validation penalties.
- **Functional Requirements Document (FRD)** (`05_FRD.md`) providing a dedicated functional behavior specification layer (inputs, validation, state machines, business rules, exception behavior) distinct from technical architecture.
- **Machine-Validated Structural Traceability** replacing manual `05_Requirement_Mapping.md` tables with native parent-child link hierarchies (`BRD -> PRD -> Feature Catalogue -> [MVP] -> FRD -> User Stories -> Execution ROADMAP -> CHANGELOG evidence`).
- **Partitioned Technical Documentation Domain** separating system design and ERDs (`07_Architecture.md`) from authoritative engineering policies, API conventions, and messaging standards (`08_Technical_Standards.md`).
- **Declarative `METADATA.md` Specification** providing a machine-validated project map and registry of document paths, versions, topologies, MVP bindings, and execution boundary compatibilities.
- **Deterministic AI Consumption Sequence** standardizing AI agent initialization starting with `METADATA.md` and navigating explicit authority layers.
- **Semantic V4-to-V5 Migration Guide** detailing the structured extraction, reorganization, and verification process to upgrade legacy documentation suites.

### Changed
- Upgraded the blueprint framework version to **Version 5**.
- Upgraded active reference examples to Version 5 (`pattern-a-multi-repo`, `pattern-b-monorepo`, `pattern-c-monolith`, `distributed-specification-boundaries`, `workspace-domain-distributed`).
- Archived the Version 4 master blueprint and active example set under `archive/v4/`.
- Updated repository navigation, adoption steps, active release state, and metadata for Version 5.
- **Corrective Version 5 Implementation Hardening:**
  - Enforced Common Document Identity Contract frontmatter across all active specification artifacts.
  - Standardized canonical MVP and FRD directory layouts (`docs/mvp/MVP-001.md`, `docs/frd/FRD-001.md`, and specs-root `mvp/` and `frd/`).
  - Normalized `METADATA.md` to a single normative `documents:` registry format for both enabled and collapsed modes.
  - Clarified execution boundary ownership cardinality (single owning boundary per user story) and reconciled evidence resolution.
  - Reconciled released Product 1.0 criteria with verified release evidence and moved unfinished tasks to unreleased future scope.
  - Removed all stale v4 milestone declarations and retired `REQUIREMENT_MAPPING.md` references from active examples.
  - Aligned unreleased Product Version changelog lifecycle language (`### Scoped`, active MVP, scoped feature versions) across all specification changelogs.
  - Reconciled distributed execution criterion `API-US-AUTH-01-002` to Product Version `1.1` matching the requirement aggregation matrix.
  - Corrected Section 13 subsection numbering (`13.3 Schema Validation Rules`) and eliminated obsolete `documentation.mvp` schema references.
  - Canonicalized template machine-status examples (`planned, in_progress, or released`, `active, deprecated, or retired`), eliminated raw pipe collisions within table cells, and normalized status casing.
  - Strengthened deterministic validation in `scripts/validate-v5.ps1` with unreleased changelog lifecycle checks, distributed story-to-roadmap version aggregation assertions, blueprint Section 13 structure checks, and template status scanning.

---

## [4] - 2026-06-21
### Added
- **Product-centric terminology** replacing project-release language with Product Versions for business capability evolution.
- **Execution Boundary model** defining boundary types, deployability, boundary roles, and ownership responsibilities across workspaces, applications, services, monoliths, packages, and infrastructure.
- **Independent Boundary Versioning** allowing deployable boundaries to version independently while explicitly declaring Compatible Product Versions.
- **Compatibility metadata governance** keeping current compatibility in deployable Execution Boundary README metadata, historical evidence in Execution Boundary CHANGELOG files, and product-level traceability in Requirement Mapping.
- **Documentation Initialization guidance** for capturing topology, adoption mode, execution boundaries, deployability, and ownership before artifact generation.
- **Distributed Specification Boundary namespace rules** for preserving `Specification Boundary + Requirement/User Story ID` identity during product-level aggregation.
- **Distributed specification example** demonstrating multiple Specification Boundaries, collision-safe story identities, product-level aggregation, and shared execution boundaries.
- **V4 Clarification (Domain-Distributed Specs Patch):**
  - Added optional **Domain-Distributed Specification Structures** for multi-domain monorepos/workspaces, enabling domain spec folders to own complete BRD/PRD/User Story/Architecture/Mapping/Decision/CHANGELOG artifact sets.
  - Established the **Single Blueprint Authority** rule (exactly one `00_Documentation_Blueprint.md` copy per repository workspace; domain folders must not duplicate it).
  - Defined the **Workspace References** (`docs/references/`) contract as non-authoritative long-lived workspace reference material.
  - Added **Pattern B Variant: Domain-Distributed Specifications Workspace** layout representation.
  - Extended validation rules and areas to check for duplicate blueprints, reference overrides, temporary/scratch content in `references/`, and lost domain namespace context in mappings.
  - Added brownfield migration guidance on partitioning a centralized spec set into domain-owned spec folders while preserving links and traceability.
- **V4 Clarification (Open Clarifications & Enhancements Patch):**
  - Extended **Boundary Roles** with **Requirement Ownership Cardinality** rules (exactly one `requirement_owner` per canonical requirement ID within a mapping scope; multiple supporting/evidence sources allowed).
  - Defined explicit **Deterministic Validation Assertions** (`PASS`, `FAIL`, `WARNING`) and fail-fast check rules within the Validation Framework.
  - Added **Domain Identity Preservation** rules to maintain canonical ID stability and lineage tracing (`legacy_ids` / `supersedes` in mappings, ADR records in Decision Log) during domain restructuring.
  - Formalized **Product Release Aggregation Rules** specifying that product-level readiness is derived from all required domain mapping files, blocking releases if any mapping remains unresolved or pending.

### Changed
- Upgraded the blueprint framework version to **Version 4**.
- Upgraded active reference examples to Version 4 and renamed Pattern A reference folders from `v3-*` to `v4-*`.
- Archived the Version 3 master blueprint and active example set under `archive/v3/`.
- Updated repository navigation, adoption steps, active release state, and metadata for Version 4.

---

## [3] - 2026-06-08
### Added
- **Project Context** as a temporary, non-authoritative adoption input for brownfield documentation and AI-assisted context normalization.
- **Evidence and Confidence Classification** to distinguish Explicit Facts, Derived Facts, Assumptions, Unknowns, and confidence levels in Project Context and validation findings.
- **Central Artifact Contracts** defining purpose, allowed content, forbidden content, dependencies, temporal scope, and authority level for each required specification and execution artifact.
- **Traceability Integrity Validation** requiring stable IDs, valid links, correct targets, supporting evidence, and temporal state.
- **Master-Service Hierarchy Rules** clarifying that master documentation owns business intent while service documentation owns implementation context.
- **Temporal Scope Rules** for state-sensitive artifacts including ROADMAP, CHANGELOG, Decision Log, and validation findings.
- **Validation Framework** with finding format and lifecycle states: Open, Resolved, Accepted Risk, and Rejected.
- **Project Context examples** and validation findings across all active reference patterns.
- **BRD business flow diagram guidance** to improve readability of business processes while keeping technical sequence details in Architecture.
- **PRD design-reference anti-fabrication rules** requiring Figma, wireframe, prototype, and external design references to be verified or explicitly provided.
- **Service README metadata standard** requiring identity, boundary, version, compatibility, status, and ownership metadata for execution-boundary READMEs.

### Changed
- Upgraded the blueprint framework version to **Version 3**.
- Upgraded active reference examples to Version 3 and renamed Pattern A reference folders from `v2-*` to `v3-*`.
- Archived the Version 2 master blueprint and active example set under `archive/v2/`.
- Updated repository navigation, adoption steps, active release state, and metadata for Version 3.

---

## [2] - 2026-06-01
### Added
- **Product Requirements Document (PRD)** (`02_PRD.md` template) to specify functional requirements, product capabilities, and wireframe references.
- **Decision Log (ADR)** (`06_Decision_Log.md` template) to document architectural, product, and technical decisions with their trade-offs.
- **Service README.md Standard** requiring service-specific context, tech stacks, setup instructions, and documentation links.
- **Service CHANGELOG.md Standard** to enforce historical, future-decoupled tracking of completed tasks.

### Changed
- Upgraded the blueprint framework version to **Version 2**.
- Replaced `03_Diagrams.md` with **`04_Architecture.md`** to house database ERDs, system flows, integration sequence diagrams, boundaries, and technical constraints.
- Renamed and reordered specification files in the template hierarchy for improved logical mapping.
- Refined `ROADMAP.md` to be strictly **future-oriented** task checklists, decoupling historical records into the new local `CHANGELOG.md`.
- Decoupled portable service documentation rules from central repository maintenance workflows, moving repository-maintenance guidelines and archival checklists to `README.md`.

---

## [1] - 2026-05-15
### Added
- Initial release of the Decoupled Specs & Distributed Roadmaps documentation framework.
- Core centralized spec templates: `01_BRD.md`, `02_User_Stories.md`, `03_Diagrams.md`, `04_Requirement_Mapping.md`.
- Core distributed execution templates: `ROADMAP.md` (Frontend/Backend task validation tables).
