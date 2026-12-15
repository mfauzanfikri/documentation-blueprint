---
blueprint_version: 6
schema_version: 1
project_id: catalog
adoption:
  kind: brownfield
  mvp_mode: collapsed
  topology: monolith
spec_repository: catalog-workspace
repositories:
  - id: catalog-workspace
  - id: documentation-blueprint
documents:
  - namespace: catalog
    id: BRD-001
    type: brd
    document_version: "1.0"
    repository: catalog-workspace
    path: docs/01_BRD.md
  - namespace: catalog
    id: PRD-001
    type: prd
    document_version: "1.0"
    repository: catalog-workspace
    path: docs/02_PRD.md
  - namespace: catalog
    id: FEATURE-CATALOGUE
    type: feature_catalogue
    document_version: "1.1"
    repository: catalog-workspace
    path: docs/03_Feature_Catalogue.md
  - namespace: inventory
    id: FRD-INV-001
    type: frd
    document_version: "1.1"
    repository: catalog-workspace
    path: docs/frd/FRD-INV-001.md
  - namespace: catalog
    id: USER-STORIES
    type: user_stories
    document_version: "1.0"
    repository: catalog-workspace
    path: docs/06_User_Stories.md
  - namespace: catalog
    id: ARCHITECTURE
    type: architecture
    document_version: "1.0"
    repository: catalog-workspace
    path: docs/07_Architecture.md
  - namespace: catalog
    id: TECHNICAL-STANDARDS
    type: technical_standards
    document_version: "1.0"
    repository: catalog-workspace
    path: docs/08_Technical_Standards.md
  - namespace: catalog
    id: FRD-001
    type: frd
    document_version: "1.1"
    repository: catalog-workspace
    path: docs/frd/FRD-001.md
  - namespace: monolith
    id: ROADMAP
    type: roadmap
    document_version: "1.0"
    repository: catalog-workspace
    path: ROADMAP.md
  - namespace: monolith
    id: CHANGELOG
    type: changelog
    document_version: "1.0"
    repository: catalog-workspace
    path: CHANGELOG.md
  - namespace: catalog
    id: VERIFICATION
    type: verification
    document_version: "1.0"
    repository: catalog-workspace
    path: docs/VERIFICATION.md
  - namespace: catalog
    id: DEPLOYMENTS
    type: deployment_history
    document_version: "1.0"
    repository: catalog-workspace
    path: docs/DEPLOYMENTS.md
execution_boundaries:
  - id: monolith
    repository: catalog-workspace
    path: .
    type: application
    deployable: true
---

# Catalog documentation map

Adoption is brownfield, MVP mode is collapsed, and topology is monolith. The active registry resolves files from this workspace. The `documentation-blueprint` repository ID locates Git history imported by the staged example.

| ID | Version | Document |
| --- | --- | --- |
| `catalog::BRD-001` | `1.0` | [brd](docs/01_BRD.md) |
| `catalog::PRD-001` | `1.0` | [prd](docs/02_PRD.md) |
| `catalog::FEATURE-CATALOGUE` | `1.1` | [feature catalogue](docs/03_Feature_Catalogue.md) |
| `inventory::FRD-INV-001` | `1.1` | [frd](docs/frd/FRD-INV-001.md) |
| `catalog::USER-STORIES` | `1.0` | [user stories](docs/06_User_Stories.md) |
| `catalog::ARCHITECTURE` | `1.0` | [architecture](docs/07_Architecture.md) |
| `catalog::TECHNICAL-STANDARDS` | `1.0` | [technical standards](docs/08_Technical_Standards.md) |
| `catalog::FRD-001` | `1.1` | [frd](docs/frd/FRD-001.md) |
| `monolith::ROADMAP` | `1.0` | [roadmap](ROADMAP.md) |
| `monolith::CHANGELOG` | `1.0` | [changelog](CHANGELOG.md) |
| `catalog::VERIFICATION` | `1.0` | [verification](docs/VERIFICATION.md) |
| `catalog::DEPLOYMENTS` | `1.0` | [deployment history](docs/DEPLOYMENTS.md) |

| Boundary | Type | Location |
| --- | --- | --- |
| `monolith` | `application` | [.](.) |
