# Central Documentation Blueprint Repository

**Author:** [@mfauzanfikri](https://github.com/mfauzanfikri)

Welcome to the central repository for distributing documentation templates under the **Product-Centric Specs & Execution Boundary Documentation** framework.

This repository serves strictly as a **central master distributor** for documentation standards. The rules, boundaries, and workflows for individual products and execution boundaries are defined inside the blueprint files themselves.

---

## Repository Navigation

For all rules and instructions regarding how to structure, write, and version documentation inside individual projects, go directly to the active blueprint:

* **[Version 6 Master Blueprint (Unreleased)](./00_Documentation_Blueprint.md):** Covers feature and delivery scope, maintenance, release and deployment evidence, the project registry, and official Database Schema and External API contracts.
* **Version 6 Reference Examples:**
  * **[Pattern A: Multi-Repository Layout](./example/pattern-a-multi-repo/):** Decoupled specification and execution-boundary repositories.
  * **[Pattern B: Single-Repository Monorepo Layout](./example/pattern-b-monorepo/):** Central `/docs/` specs with multiple execution boundaries under one workspace.
  * **[Pattern C: Single-Repository Monolith Layout](./example/pattern-c-monolith/):** Central `/docs/` specs and one deployable monolith execution boundary demonstrating collapsed no-MVP mode.
  * **[Distributed Specification Boundaries](./example/distributed-specification-boundaries/):** Catalog and Inventory specs under `product-docs/` with separate namespaces and shared execution boundaries.
  * **[Domain-Distributed Workspace Layout](./example/workspace-domain-distributed/):** Catalog and Inventory specs at the workspace root with a shared registry, blueprint, and execution boundaries.
* **Optional V6 Tooling:** The [Python initializer](./scripts/init_blueprint.py) bootstraps project documentation. The [Python validator](./scripts/validate_blueprint.py) checks the registry and artifact references. Install the validator's [PyYAML dependency](./scripts/requirements-validator.txt) before running it.
* **[Archived Blueprint Directory](./archive/):** Frozen historical major versions of the blueprint framework and their corresponding example codebases.

---

## Repository Directory Layout & Naming Conventions

This repository is structured as follows, adhering to explicit naming conventions for active versus archived examples:

* **Active Example Convention:** Each reference layout has its own directory under `./example/`.
* **Archived Example Convention:** Frozen at `./archive/v<major>/v<major>_example_service/`.

```text
documentation-blueprint/
├── 00_Documentation_Blueprint.md  # Version 6 master (unreleased)
├── CHANGELOG.md                  # Central history of framework upgrades (Major-only)
├── README.md                     # Repository entrypoint guide (this file)
├── example/                      # Container for active reference implementations
│   ├── distributed-specification-boundaries/
│   ├── pattern-a-multi-repo/     # Pattern A: Multi-Repository reference example
│   ├── pattern-b-monorepo/       # Pattern B: Monorepo reference example
│   ├── pattern-c-monolith/       # Pattern C: Monolith reference example (Collapsed MVP)
│   └── workspace-domain-distributed/ # Domain-Distributed Monorepo reference example
├── archive/                      # Frozen versions and their reference examples
│   ├── v1/
│   ├── v2/
│   ├── v3/
│   ├── v4/
│   └── v5/
└── scripts/                      # Initializer, validator, and validator dependency
```

---

## How to Adopt an Example

To bootstrap a new project from one of the reference examples, follow these steps:

| Step | Action |
| :--- | :--- |
| 1 | **Pick a layout.** Choose Pattern A, B, C, distributed specification boundaries, or the domain-distributed workspace. |
| 2 | **Bootstrap your project.** Run the optional initializer in the project root, or in the specification repository for Pattern A. The command below installs the V6 master under `docs/` and creates the metadata and adoption summary. |
| 3 | **Adapt the example.** Use the selected layout as a reference. Replace example IDs, paths, targets, and simulated evidence with your project's own records. Pattern A uses separate specification, backend, and frontend checkouts. |
| 4 | **Fill in the registry and specs.** Record adoption choices, artifact paths, and execution boundaries in root `METADATA.md`. Use an MVP or direct product scope to select feature versions from the Catalogue. Use FRDs for behavior and requirements. |
| 5 | **Record ownership and validate.** Assign verification criteria in the owning boundary's `ROADMAP.md`. Run the validator on root `METADATA.md`, supplying `--checkout REPOSITORY=PATH` for referenced checkouts as needed. |

For an existing monorepo with MVPs, run this from the destination project root. Replace `/path/to/distributor` with the path to this checkout.

```console
python "/path/to/distributor/scripts/init_blueprint.py" --adoption brownfield --topology monorepo --mvp-mode enabled
```

To validate the reference examples as supplied, use a distributor checkout that contains the V5 Git history pinned in their approval and release records.

### Pattern Selection Guide

| Pattern | Layout | When to Use |
| :--- | :--- | :--- |
| **A — Multi-Repository** | Specs and each execution boundary in separate Git repositories | Independent deployment cadences; separate ownership per boundary |
| **B — Monorepo** | Single repository with `docs/` specs and multiple execution boundaries | Shared workspace; multiple applications, services, packages, or infrastructure boundaries |
| **C — Monolith** | Single repository with `docs/` specs and one deployable application boundary | Single deployable product implementation; ideal for collapsed no-MVP mode |

---

## Central Blueprint Update & Contribution Workflow

To propose or execute a major paradigm shift to the centralized documentation standards, follow this step-by-step central repository maintenance workflow:

### 1. Draft State & Naming Convention

To prevent upcoming framework versions from appearing officially active before formal approval:

* **Temporary Plan File:** Proposed blueprint revisions under review must be written in a temporary `plan.v<major>.blueprint.md` file at the repository root.
* **Root Changelog Draft Tag:** In the root `CHANGELOG.md`, the version entry for an upcoming framework version should be explicitly marked as draft/unreleased until release.

### 2. Concrete Archival Process

Before modifying active repository files for a new major version, freeze the legacy standard:

1. Create the target archive directory `archive/v<previous_major>/` if it does not exist.
2. Copy the active master blueprint `00_Documentation_Blueprint.md` into `archive/v<previous_major>/00_Documentation_Blueprint.md`.
3. Copy the active root `./example/` pattern directories into `archive/v<previous_major>/v<previous_major>_example_service/` to freeze the reference structure.

### 3. Upgrading Master Specifications & Reference Examples

Apply changes to the root master files after approval:

1. Update the active root `00_Documentation_Blueprint.md` with the approved final content of the new blueprint version.
2. Restructure and upgrade all reference example specifications and execution boundaries inside `./example/` to be compliant with the new master specification version.

### 4. Releasing and Final Cleanup

To officially publish the new centralized standard:

1. Update this root `README.md` to reference the new active blueprint version, update the navigation folder structure tree, and update the Current Release State.
2. Update the root `CHANGELOG.md` entry by removing the draft tag and replacing it with the active release date.
3. Remove temporary `plan.v<major>.blueprint.md` files from tracked release assets before publishing unless there is explicit approval to publish the plan.
4. Commit the finalized assets and publish them through the approved repository workflow.

---

## Current Release State

* **Version 6 (Unreleased):** The candidate [master blueprint](./00_Documentation_Blueprint.md), [five reference layouts](./example/), and [unreleased changes](./CHANGELOG.md#6---unreleased) are available in this working tree.
* **Latest Published Release (Version 5):** The master and examples from tag `v5` are preserved in [archive/v5/](./archive/v5/).
* **Archived Release (Version 4):** Framework Version 4 is frozen and archived inside [archive/v4/](./archive/v4/).
* **Archived Release (Version 3):** Framework Version 3 is frozen and archived inside [archive/v3/](./archive/v3/).
* **Archived Release (Version 2):** Framework Version 2 is frozen and archived inside [archive/v2/](./archive/v2/).
* **Archived Release (Version 1):** Framework Version 1 is frozen and archived inside [archive/v1/](./archive/v1/).

---

## Framework Versioning Rules

The central blueprint framework uses **Major-only versioning** (e.g. `5`, `6`).

* **No Minor or Patch Segments:** Minor segments such as `X.Y` or `X.Y.Z` are never used for the blueprint framework. Formatting adjustments, typographic corrections, or minor clarifications are made directly in-place without version increments.
* **Separation of Concerns:** Any other versioning systems used by individual projects, Product Versions, or Boundary Versions are defined and governed exclusively within the active [00_Documentation_Blueprint.md](./00_Documentation_Blueprint.md). This repository `README.md` does not duplicate or redefine those implementation rules.

---

## Metadata & Copyright

* **Framework:** Product-Centric Specs & Execution Boundary Documentation Framework
* **Release Candidate:** Version 6 (Unreleased)
* **Author:** [@mfauzanfikri](https://github.com/mfauzanfikri)
* **License:** MIT
* **Copyright:** (c) 2026 mfauzanfikri. All rights reserved.
