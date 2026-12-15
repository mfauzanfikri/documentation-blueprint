---
document_id: CHANGELOG
document_type: changelog
namespace: monolith
document_version: "1.0"
blueprint_version: 6
---

# Monolith Changelog — Stage B example

These simulated release records preserve the Catalog baseline from the [approved source scope](docs/02_PRD.md). The [verification records](docs/VERIFICATION.md) identify the tested build combination. The release sequence is independent of installation.

## 1.0.0

Deliver Catalog and Inventory in a single boundary.

## 1.0.1

Restore rejection of inactive categories.

```yaml
boundary: "monolith"
releases:
  - version: "1.0.0"
    build: "catalog-monolith-ci-100"
    sequence: 1
    scope: "catalog::PROD-CATALOG"
    approval_scope: "catalog::PROD-CATALOG"
    product_version: "1.0"
    change: "Deliver Catalog and Inventory in a single boundary."
    features:
      - id: "catalog::F-002"
        version: "v1.0"
        frd:
          id: "catalog::FRD-001"
          repository: "documentation-blueprint"
          commit: "8491f2be1b43916325ad2210a7714b4c6fccf67e"
          path: "example/pattern-c-monolith/docs/frd/FRD-001.md"
          requirement: "catalog::FR-002-03"
      - id: "inventory::F-INV-001"
        version: "v1.0"
        frd:
          id: "inventory::FRD-INV-001"
          repository: "documentation-blueprint"
          commit: "8491f2be1b43916325ad2210a7714b4c6fccf67e"
          path: "example/workspace-domain-distributed/inventory/frd/FRD-001.md"
          requirement: "inventory::FR-INV-001-01"
    verification:
      - criterion: "monolith::VC-001"
        evidence: "monolith-baseline"
      - criterion: "monolith::VC-002"
        evidence: "monolith-baseline"
  - version: "1.0.1"
    build: "catalog-monolith-ci-122"
    sequence: 4
    scope: "monolith-category-hotfix"
    approval_scope: "catalog::PROD-CATALOG"
    product_version: "1.0"
    change: "Restore rejection of inactive categories."
    features:
      - id: "catalog::F-002"
        version: "v1.0"
        frd:
          id: "catalog::FRD-001"
          repository: "documentation-blueprint"
          commit: "8491f2be1b43916325ad2210a7714b4c6fccf67e"
          path: "example/pattern-c-monolith/docs/frd/FRD-001.md"
          requirement: "catalog::FR-002-03"
      - id: "inventory::F-INV-001"
        version: "v1.0"
        frd:
          id: "inventory::FRD-INV-001"
          repository: "documentation-blueprint"
          commit: "8491f2be1b43916325ad2210a7714b4c6fccf67e"
          path: "example/workspace-domain-distributed/inventory/frd/FRD-001.md"
          requirement: "inventory::FR-INV-001-01"
    verification:
      - criterion: "monolith::VC-003"
        evidence: "monolith-hotfix"
```
