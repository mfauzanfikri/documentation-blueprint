---
document_id: FEATURE-CATALOGUE
document_type: feature_catalogue
namespace: catalog
document_version: "1.1"
blueprint_version: 6
status: active
---

# Catalog feature catalogue

| Feature | Current definition | Product capability |
| --- | --- | --- |
| `catalog::F-002` | `v1.1` | `catalog::PC-001` |
| `inventory::F-INV-001` | `v1.0` | `inventory::PC-001` |

See the [direct product capabilities](02_PRD.md) for the product outcomes.

## Definition history

| Feature | Definition | Behavioral change and source |
| --- | --- | --- |
| `catalog::F-002` | `v1.0` | Active-category assignment and positive base pricing. See [Catalog FRD](frd/FRD-001.md) and the Git revision pinned by the approved scope. |
| `catalog::F-002` | `v1.1` | Retains the v1.0 rules and adds SKU whitespace normalization (`FR-004`). See [Catalog FRD](frd/FRD-001.md). |
| `inventory::F-INV-001` | `v1.0` | Restrict stock adjustments to an authorized warehouse manager. See [Inventory FRD](frd/FRD-INV-001.md). |

## Target versions by delivery scope

| Feature | Definition | Delivery scope | Target versions |
| --- | --- | --- | --- |
| `catalog::F-002` | `v1.0` | `catalog::PROD-CATALOG` | `monolith:1.0.0` |
| `inventory::F-INV-001` | `v1.0` | `catalog::PROD-CATALOG` | `monolith:1.0.0` |
| `catalog::F-002` | `v1.0` | `monolith-category-hotfix` | `monolith:1.0.1` |
