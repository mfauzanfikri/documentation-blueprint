---
document_id: ROADMAP
document_type: roadmap
namespace: monolith
document_version: "1.0"
blueprint_version: 6
---

# Monolith scope ownership

| Criterion | Scope | Requirement | Role |
| --- | --- | --- | --- |
| `monolith::VC-001` | `catalog::PROD-CATALOG` | `catalog::FR-002-03` | `requirement_owner` |
| `monolith::VC-002` | `catalog::PROD-CATALOG` | `inventory::FR-INV-001-01` | `requirement_owner` |

## Maintenance planning snapshot

Plan the active-category fix against the already released direct product scope. The separate maintenance target is shown in the [Changelog](CHANGELOG.md).

```yaml
work:
  - id: "monolith::VC-003"
    scope: "monolith-category-hotfix"
    source_scope: "catalog::PROD-CATALOG"
    supported_product_version: "1.0"
    kind: "hotfix"
    state: "planned"
    planned_sequence: 3
    target_version: "1.0.1"
    feature: "catalog::F-002"
    feature_version: "v1.0"
    requirement: "catalog::FR-002-03"
    candidate_builds: ["catalog-monolith-ci-122"]
```
