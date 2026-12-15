---
document_id: VERIFICATION
document_type: verification
namespace: catalog
document_version: "1.0"
blueprint_version: 6
---

# Monolith build verification

Simulated checks for the directly approved product delivery and its maintenance regression. The patch restores HTTP 422 for an inactive category while keeping active-category creation successful.

```yaml
evidence:
  - id: "monolith-baseline"
    environment: "compatibility-lab"
    applies_to: ["production"]
    state:
      builds:
        monolith: "catalog-monolith-ci-100"
      schema: "schema-1"
      config: "config-1"
    checks:
      "monolith::VC-001": "pass"
      "monolith::VC-002": "pass"
  - id: "monolith-hotfix"
    environment: "compatibility-lab"
    applies_to: ["production"]
    state:
      builds:
        monolith: "catalog-monolith-ci-122"
      schema: "schema-1"
      config: "config-1"
    checks:
      "monolith::VC-003": "pass"
    observations:
      - {criterion: "monolith::VC-003", case: "inactive category", expected_http: 422, observed_http: 422}
      - {criterion: "monolith::VC-003", case: "active category", expected_http: 201, observed_http: 201}
```
