---
document_id: ARCHITECTURE
document_type: architecture
namespace: catalog
document_version: "1.0"
blueprint_version: 6
---

# Catalog execution architecture

| Boundary | Responsibility and interaction |
| --- | --- |
| `backend` | Owns product category assignment. It reads the Catalog view, consumes the supplier category operation, and applies `catalog::FR-002-03`. |
| `frontend` | Owns the Inventory stock room interaction in this example and calls the backend for Catalog operations. |

The [database contract](contracts/catalog-category.sql) describes the view consumed by the backend. The [External API Contract](contracts/supplier-category.yaml) describes the consumed supplier operation. The [project registry](../METADATA.md) locates the active artifacts and boundaries.
