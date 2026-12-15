---
document_id: ROADMAP
document_type: roadmap
namespace: frontend
document_version: "1.0"
blueprint_version: 6
---

# Frontend scope ownership

| Criterion | Scope | Requirement | Role |
| --- | --- | --- | --- |
| `frontend::VC-001` | `catalog::MVP-001` | `inventory::FR-INV-001-01` | `requirement_owner` |

## Maintenance planning snapshot

The client runtime refresh has its own work ID and technical criterion. It preserves the existing Inventory feature definition. See the [release](CHANGELOG.md).

```yaml
work:
  - id: "frontend::VC-002"
    scope: "inventory-runtime-refresh"
    source_scope: "catalog::MVP-001"
    supported_product_version: "1.0"
    kind: "technical_upgrade"
    state: "planned"
    planned_sequence: 3
    target_version: "1.0.1"
    requirements: []
    criterion: "Inventory authorization smoke check on the updated frontend runtime"
    candidate_builds: ["catalog-frontend-ci-109"]
```
