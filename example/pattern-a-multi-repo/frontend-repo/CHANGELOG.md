---
document_id: CHANGELOG
document_type: changelog
namespace: frontend
document_version: "1.0"
blueprint_version: 6
---

# Frontend Changelog — Stage B example

These simulated release records preserve the Catalog baseline from the [approved source scope](catalog-workspace:docs/mvp/MVP-001.md). The [verification records](catalog-workspace:docs/VERIFICATION.md) identify the tested build combination. The release sequence is independent of installation.

## 1.0.0

Deliver stock room authorization.

## 1.0.1

Refresh the client runtime and retain stock room behavior.

```yaml
boundary: "frontend"
releases:
  - version: "1.0.0"
    build: "catalog-frontend-ci-100"
    sequence: 1
    scope: "catalog::MVP-001"
    approval_scope: "catalog::MVP-001"
    product_version: "1.0"
    change: "Deliver stock room authorization."
    features:
      - id: "inventory::F-INV-001"
        version: "v1.0"
        frd:
          id: "inventory::FRD-INV-001"
          repository: "documentation-blueprint"
          commit: "8491f2be1b43916325ad2210a7714b4c6fccf67e"
          path: "example/workspace-domain-distributed/inventory/frd/FRD-001.md"
          requirement: "inventory::FR-INV-001-01"
    verification:
      - criterion: "frontend::VC-001"
        evidence: "catalog-baseline"
  - version: "1.0.1"
    build: "catalog-frontend-ci-109"
    sequence: 4
    scope: "inventory-runtime-refresh"
    approval_scope: "catalog::MVP-001"
    product_version: "1.0"
    change: "Refresh the client runtime and retain stock room behavior."
    features:
      - id: "inventory::F-INV-001"
        version: "v1.0"
        frd:
          id: "inventory::FRD-INV-001"
          repository: "documentation-blueprint"
          commit: "8491f2be1b43916325ad2210a7714b4c6fccf67e"
          path: "example/workspace-domain-distributed/inventory/frd/FRD-001.md"
          requirement: "inventory::FR-INV-001-01"
    verification:
      - criterion: "frontend::VC-002"
        evidence: "catalog-maintenance-pair"
```
