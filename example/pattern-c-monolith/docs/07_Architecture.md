---
document_id: ARCHITECTURE
document_type: architecture
namespace: catalog
document_version: "1.0"
blueprint_version: 6
---

# Monolith execution architecture

`monolith` owns both Catalog product management and Inventory stock room access, with a direct product delivery scope. These behaviors use internal application logic and local persistence in this reference slice. There is no shared database view contract or external provider consumed by this example.

[Product scope](02_PRD.md) · [Project registry](../METADATA.md)
