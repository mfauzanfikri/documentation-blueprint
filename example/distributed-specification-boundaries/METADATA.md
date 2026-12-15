---
blueprint_version: 6
schema_version: 1
project_id: catalog
adoption:
  kind: brownfield
  mvp_mode: enabled
  topology: monorepo
spec_repository: catalog-workspace
repositories:
- id: catalog-workspace
- id: documentation-blueprint
documents:
- namespace: catalog
  id: BRD-001
  type: brd
  document_version: '1.0'
  repository: catalog-workspace
  path: docs/01_BRD.md
- namespace: catalog
  id: PRD-001
  type: prd
  document_version: '1.0'
  repository: catalog-workspace
  path: docs/02_PRD.md
- namespace: catalog
  id: FEATURE-CATALOGUE
  type: feature_catalogue
  document_version: '1.1'
  repository: catalog-workspace
  path: docs/03_Feature_Catalogue.md
- namespace: inventory
  id: FRD-INV-001
  type: frd
  document_version: '1.1'
  repository: catalog-workspace
  path: product-docs/inventory/frd/FRD-INV-001.md
- namespace: catalog
  id: USER-STORIES
  type: user_stories
  document_version: '1.0'
  repository: catalog-workspace
  path: product-docs/catalog/06_User_Stories.md
- namespace: catalog
  id: ARCHITECTURE
  type: architecture
  document_version: '1.0'
  repository: catalog-workspace
  path: docs/07_Architecture.md
- namespace: catalog
  id: TECHNICAL-STANDARDS
  type: technical_standards
  document_version: '1.0'
  repository: catalog-workspace
  path: docs/08_Technical_Standards.md
- namespace: catalog
  id: FRD-001
  type: frd
  document_version: '1.2'
  repository: catalog-workspace
  path: product-docs/catalog/frd/catalog.md
- namespace: catalog
  id: MVP-001
  type: mvp
  document_version: '1.0'
  repository: catalog-workspace
  path: docs/mvp/MVP-001.md
- namespace: catalog
  id: MVP-002
  type: mvp
  document_version: '1.0'
  repository: catalog-workspace
  path: docs/mvp/MVP-002.md
- namespace: catalog
  id: DBS-001
  type: database_schema
  document_version: '2'
  repository: catalog-workspace
  path: docs/contracts/catalog-category.sql
- namespace: catalog
  id: EAC-001
  type: external_api_contract
  document_version: '2'
  repository: catalog-workspace
  path: docs/contracts/supplier-category.yaml
- namespace: backend
  id: ROADMAP
  type: roadmap
  document_version: '1.0'
  repository: catalog-workspace
  path: apps/backend/ROADMAP.md
- namespace: backend
  id: CHANGELOG
  type: changelog
  document_version: '1.0'
  repository: catalog-workspace
  path: apps/backend/CHANGELOG.md
- namespace: frontend
  id: ROADMAP
  type: roadmap
  document_version: '1.0'
  repository: catalog-workspace
  path: apps/frontend/ROADMAP.md
- namespace: frontend
  id: CHANGELOG
  type: changelog
  document_version: '1.0'
  repository: catalog-workspace
  path: apps/frontend/CHANGELOG.md
- namespace: catalog
  id: VERIFICATION
  type: verification
  document_version: '1.0'
  repository: catalog-workspace
  path: docs/VERIFICATION.md
- namespace: catalog
  id: DEPLOYMENTS
  type: deployment_history
  document_version: '1.0'
  repository: catalog-workspace
  path: docs/DEPLOYMENTS.md
- namespace: inventory
  id: USER-STORIES
  type: user_stories
  document_version: '1.0'
  repository: catalog-workspace
  path: product-docs/inventory/06_User_Stories.md
execution_boundaries:
- id: backend
  repository: catalog-workspace
  path: apps/backend
  type: service
  deployable: true
- id: frontend
  repository: catalog-workspace
  path: apps/frontend
  type: application
  deployable: true
---

# Catalog documentation map

Adoption: brownfield, enabled, monorepo.

The documentation-blueprint checkout supplies the imported Git history.

| ID | Version | Document |
| --- | --- | --- |
| `catalog::BRD-001` | `1.0` | [brd](docs/01_BRD.md) |
| `catalog::PRD-001` | `1.0` | [prd](docs/02_PRD.md) |
| `catalog::FEATURE-CATALOGUE` | `1.1` | [feature catalogue](docs/03_Feature_Catalogue.md) |
| `inventory::FRD-INV-001` | `1.1` | [frd](product-docs/inventory/frd/FRD-INV-001.md) |
| `catalog::USER-STORIES` | `1.0` | [user stories](product-docs/catalog/06_User_Stories.md) |
| `catalog::ARCHITECTURE` | `1.0` | [architecture](docs/07_Architecture.md) |
| `catalog::TECHNICAL-STANDARDS` | `1.0` | [technical standards](docs/08_Technical_Standards.md) |
| `catalog::FRD-001` | `1.2` | [frd](product-docs/catalog/frd/catalog.md) |
| `catalog::MVP-001` | `1.0` | [mvp](docs/mvp/MVP-001.md) |
| `catalog::MVP-002` | `1.0` | [mvp](docs/mvp/MVP-002.md) |
| `catalog::DBS-001` | `2` | [database schema](docs/contracts/catalog-category.sql) |
| `catalog::EAC-001` | `2` | [external api contract](docs/contracts/supplier-category.yaml) |
| `backend::ROADMAP` | `1.0` | [roadmap](apps/backend/ROADMAP.md) |
| `backend::CHANGELOG` | `1.0` | [changelog](apps/backend/CHANGELOG.md) |
| `frontend::ROADMAP` | `1.0` | [roadmap](apps/frontend/ROADMAP.md) |
| `frontend::CHANGELOG` | `1.0` | [changelog](apps/frontend/CHANGELOG.md) |
| `catalog::VERIFICATION` | `1.0` | [verification](docs/VERIFICATION.md) |
| `catalog::DEPLOYMENTS` | `1.0` | [deployment history](docs/DEPLOYMENTS.md) |
| `inventory::USER-STORIES` | `1.0` | [user stories](product-docs/inventory/06_User_Stories.md) |

| Boundary | Type | Location |
| --- | --- | --- |
| `backend` | `service` | [apps/backend](apps/backend) |
| `frontend` | `application` | [apps/frontend](apps/frontend) |
