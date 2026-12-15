---
document_id: ROADMAP
document_type: roadmap
namespace: backend
document_version: "1.0"
blueprint_version: 6
---

# Backend scope ownership

| Criterion | Scope | Requirement | Role |
| --- | --- | --- | --- |
| `backend::VC-001` | `catalog::MVP-001` | `catalog::FR-002-03` | `requirement_owner` |
| `backend::VC-002` | `catalog::MVP-002` | `catalog::FR-004` | `requirement_owner` |
| `backend::VC-009` | `catalog::MVP-002` | `inventory::FR-004` | `requirement_owner` |

## Maintenance planning snapshot

The patch was planned while the next beta was running on staging. Product version `1.0` was already released under MVP-001. The independent maintenance scope restores the same approved behavior. See the [released patch](CHANGELOG.md).

```yaml
work:
  - id: "backend::VC-003"
    scope: "catalog-category-hotfix"
    source_scope: "catalog::MVP-001"
    supported_product_version: "1.0"
    kind: "hotfix"
    state: "planned"
    planned_sequence: 3
    target_version: "1.0.1"
    feature: "catalog::F-002"
    feature_version: "v1.0"
    requirement: "catalog::FR-002-03"
    candidate_builds: ["catalog-backend-ci-183", "catalog-backend-ci-184"]
```
