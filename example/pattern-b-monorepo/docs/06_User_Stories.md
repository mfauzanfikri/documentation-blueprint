---
document_id: USER-STORIES
document_type: user_stories
namespace: catalog
document_version: "1.0"
blueprint_version: 6
status: active
---

# Catalog and Inventory User Stories

| Story | Actor and outcome | Requirement |
| --- | --- | --- |
| `catalog::US-001` | As a catalog editor, I want invalid category assignments rejected so that products reference active categories. | `catalog::FR-002-03` |
| `inventory::US-001` | As a stock room operator, I want adjustments restricted to warehouse managers so that unauthorized changes are blocked. | `inventory::FR-INV-001-01` |
| `catalog::US-002` | As a catalog editor, I want surrounding SKU whitespace trimmed when I submit a form so that pasted SKUs are evaluated consistently. | `catalog::FR-004` |

The two `US-001` IDs are distinct because each belongs to a different specification namespace.
