---
document_id: PRD-001
document_type: prd
namespace: catalog
document_version: "1.0"
blueprint_version: 6
status: approved
target_versions:
  monolith: "1.0.0"
features:
  - id: "catalog::F-002"
    version: "v1.0"
    requirements: ["catalog::FR-002-03"]
  - id: "inventory::F-INV-001"
    version: "v1.0"
    requirements: ["inventory::FR-INV-001-01"]
approval:
  scope: "catalog::PROD-CATALOG"
  features:
    - id: "catalog::F-002"
      version: "v1.0"
      frds:
        - id: "catalog::FRD-001"
          repository: documentation-blueprint
          commit: "8491f2be1b43916325ad2210a7714b4c6fccf67e"
          path: example/pattern-c-monolith/docs/frd/FRD-001.md
          requirements:
            - id: "catalog::FR-002-03"
              required_criteria: ["monolith::VC-001"]
    - id: "inventory::F-INV-001"
      version: "v1.0"
      frds:
        - id: "inventory::FRD-INV-001"
          repository: documentation-blueprint
          commit: "8491f2be1b43916325ad2210a7714b4c6fccf67e"
          path: example/workspace-domain-distributed/inventory/frd/FRD-001.md
          requirements:
            - id: "inventory::FR-INV-001-01"
              required_criteria: ["monolith::VC-002"]
---

# Catalog PRD — Direct product delivery

Deliver active-category assignment in Catalog and stock room adjustment authorization in Inventory. The approved partial scope includes `catalog::FR-002-03` and `inventory::FR-INV-001-01`. Catalog pricing (`catalog::FR-002-02`) remains outside this delivery. The approval uses retained V5 Git revisions for the behavior baseline.

| Capability | Objective | Product outcome |
| --- | --- | --- |
| `catalog::PC-001` | `catalog::BO-001` | Editors assign products only to active categories. |
| `inventory::PC-001` | `catalog::BO-002` | Unauthorized stock adjustments are rejected. |

[Business requirements](01_BRD.md) · [Feature definitions](03_Feature_Catalogue.md)
