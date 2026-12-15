---
document_id: FEATURE-CATALOGUE
document_type: feature_catalogue
namespace: catalog
document_version: "1.1"
blueprint_version: 6
status: active
---

# Catalog feature catalogue

The [product capability definitions](02_PRD.md) identify the outcomes behind Catalog and Inventory.

| Feature | Current definition | Product capability |
| --- | --- | --- |
| `catalog::F-002` | `v1.1` | `catalog::PC-001` |
| `inventory::F-INV-001` | `v1.1` | `inventory::PC-001` |

## Definition history

| Feature | Definition | Behavioral change and source |
| --- | --- | --- |
| `catalog::F-002` | `v1.0` | Active-category assignment and positive base pricing. See [Catalog FRD](../product-docs/catalog/frd/catalog.md) and the Git revision pinned by the approved scope. |
| `catalog::F-002` | `v1.1` | Retains the v1.0 rules and adds SKU whitespace normalization (`FR-004`). See [Catalog FRD](../product-docs/catalog/frd/catalog.md). |
| `inventory::F-INV-001` | `v1.0` | Restrict stock adjustments to an authorized warehouse manager. See [Inventory FRD](../product-docs/inventory/frd/FRD-INV-001.md). |
| `inventory::F-INV-001` | `v1.1` | Retains stock authorization and adds the saved stock room note (`FR-004`). See [Inventory FRD](../product-docs/inventory/frd/FRD-INV-001.md). |

## Target versions by delivery scope

| Feature | Definition | Delivery scope | Target versions |
| --- | --- | --- | --- |
| `catalog::F-002` | `v1.0` | `catalog::MVP-001` | `backend:1.0.0` |
| `inventory::F-INV-001` | `v1.0` | `catalog::MVP-001` | `frontend:1.0.0` |
| `catalog::F-002` | `v1.1` | `catalog::MVP-002` | `backend:1.2.0` |
| `catalog::F-002` | `v1.0` | `catalog-category-hotfix` | `backend:1.0.1` |
| `inventory::F-INV-001` | `v1.1` | `catalog::MVP-002` | `backend:1.2.0` |
