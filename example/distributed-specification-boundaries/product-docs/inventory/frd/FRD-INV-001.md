---
document_id: FRD-INV-001
document_type: frd
namespace: inventory
document_version: '1.1'
blueprint_version: 6
scope:
  kind: capability
  id: inventory::PC-001
---

# Inventory stock room access

### Feature: F-INV-001 v1.0

#### FR-INV-001-01: Stock room adjustment authorization

Stock adjustments require the warehouse manager role. Reject an unauthorized request with HTTP 403 and emit an audit record. An authorized adjustment returns HTTP 200.

### Feature: F-INV-001 v1.1

#### FR-004: Stock room note

Show the saved note.
