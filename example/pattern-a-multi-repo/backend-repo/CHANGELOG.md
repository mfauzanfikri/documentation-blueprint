---
document_id: CHANGELOG
document_type: changelog
namespace: backend
document_version: "1.0"
blueprint_version: 6
---

# Backend Changelog — Stage B example

These simulated release records preserve the Catalog baseline from the [approved source scope](catalog-workspace:docs/mvp/MVP-001.md). The [verification records](catalog-workspace:docs/VERIFICATION.md) identify the tested build combination. The release sequence is independent of installation.

The staged contract pins identify the exact revision-1 files retained with these simulated releases. Current contracts are resolved independently through the [registry](catalog-workspace:METADATA.md).

## 1.0.0

Deliver active-category validation.

## 1.0.1

Restore rejection of inactive categories.

```yaml
boundary: "backend"
releases:
  - version: "1.0.0"
    build: "catalog-backend-ci-100"
    sequence: 1
    scope: "catalog::MVP-001"
    approval_scope: "catalog::MVP-001"
    product_version: "1.0"
    change: "Deliver active-category validation."
    features:
      - id: "catalog::F-002"
        version: "v1.0"
        frd:
          id: "catalog::FRD-001"
          repository: "documentation-blueprint"
          commit: "8491f2be1b43916325ad2210a7714b4c6fccf67e"
          path: "example/pattern-b-monorepo/docs/frd/FRD-001.md"
          requirement: "catalog::FR-002-03"
    contracts:
      - id: "catalog::DBS-001"
        revision: "1"
        repository: catalog-workspace
        path: docs/contracts/history/catalog-category-r1.sql
        sha256: "d43aecac6195d2a615619589e5a3ceaebfb0110055fa5d25b74793af72f0acf8"
        object: catalog_category
        columns: {category_id: INTEGER, deleted_at: TEXT}
      - id: "catalog::EAC-001"
        revision: "1"
        repository: catalog-workspace
        path: docs/contracts/history/supplier-category-r1.yaml
        sha256: "beac3fd7445209a196de7b7593ffc4527e3b8338b67a2138e4d0c5019709b313"
        operation: getCategory
    verification:
      - criterion: "backend::VC-001"
        evidence: "catalog-baseline"
  - version: "1.0.1"
    build: "catalog-backend-ci-184"
    sequence: 4
    scope: "catalog-category-hotfix"
    approval_scope: "catalog::MVP-001"
    product_version: "1.0"
    change: "Restore rejection of inactive categories."
    features:
      - id: "catalog::F-002"
        version: "v1.0"
        frd:
          id: "catalog::FRD-001"
          repository: "documentation-blueprint"
          commit: "8491f2be1b43916325ad2210a7714b4c6fccf67e"
          path: "example/pattern-b-monorepo/docs/frd/FRD-001.md"
          requirement: "catalog::FR-002-03"
    contracts:
      - id: "catalog::DBS-001"
        revision: "1"
        repository: catalog-workspace
        path: docs/contracts/history/catalog-category-r1.sql
        sha256: "d43aecac6195d2a615619589e5a3ceaebfb0110055fa5d25b74793af72f0acf8"
        object: catalog_category
        columns: {category_id: INTEGER, deleted_at: TEXT}
      - id: "catalog::EAC-001"
        revision: "1"
        repository: catalog-workspace
        path: docs/contracts/history/supplier-category-r1.yaml
        sha256: "beac3fd7445209a196de7b7593ffc4527e3b8338b67a2138e4d0c5019709b313"
        operation: getCategory
    verification:
      - criterion: "backend::VC-003"
        evidence: "catalog-maintenance-pair"
```
