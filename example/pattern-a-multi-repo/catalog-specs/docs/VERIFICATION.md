---
document_id: VERIFICATION
document_type: verification
namespace: catalog
document_version: "1.0"
blueprint_version: 6
---

# Catalog build verification

Simulated test results for the Catalog and Inventory criteria. Applicability is limited to the build pair, schema, and configuration in each record. The run for build `catalog-backend-ci-184` expects HTTP 422 for an inactive category and successful creation for an active one. The first candidate fails the inactive-category check, and the released candidate passes. The Inventory check exercises authorization on the updated frontend runtime.

```yaml
evidence:
  - id: "catalog-baseline"
    environment: "compatibility-lab"
    applies_to: ["production"]
    state:
      builds:
        backend: "catalog-backend-ci-100"
        frontend: "catalog-frontend-ci-100"
      schema: "schema-1"
      config: "config-1"
    checks:
      "backend::VC-001": "pass"
      "frontend::VC-001": "pass"
  - id: "catalog-hotfix-candidate"
    environment: "compatibility-lab"
    applies_to: ["production"]
    state:
      builds:
        backend: "catalog-backend-ci-183"
        frontend: "catalog-frontend-ci-109"
      schema: "schema-1"
      config: "config-1"
    checks:
      "backend::VC-003": "fail"
    observations:
      - {criterion: "backend::VC-003", case: "inactive category", expected_http: 422, observed_http: 201}
  - id: "catalog-maintenance-pair"
    environment: "compatibility-lab"
    applies_to: ["production"]
    state:
      builds:
        backend: "catalog-backend-ci-184"
        frontend: "catalog-frontend-ci-109"
      schema: "schema-1"
      config: "config-1"
    checks:
      "backend::VC-003": "pass"
      "frontend::VC-002": "pass"
    observations:
      - {criterion: "backend::VC-003", case: "inactive category", expected_http: 422, observed_http: 422}
      - {criterion: "backend::VC-003", case: "active category", expected_http: 201, observed_http: 201}
```

## Supplier category payload fixtures

The local OpenAPI response schemas are checked against these synthetic observations. Both schema revisions consume the same operation and provider version label. Matches establish fixture compatibility. Real provider compatibility remains unverified in staging.

```yaml
provider_observations:
  source: synthetic supplier fixture
  environment: local contract fixture
  observed_at: "2026-12-15"
  artifact: "catalog::EAC-001"
  operation: getCategory
  provider_version: "v1"
  samples:
    - id: revision-1-payload
      payload: {category_id: 101, deleted_at: null}
      expected_shape: {"1": match, "2": mismatch}
    - id: same-provider-label-field-change
      payload: {category_id: 101, archived_at: null}
      expected_shape: {"1": mismatch, "2": match}
    - id: wrong-archive-field-type
      payload: {category_id: 101, archived_at: 15}
      expected_shape: {"1": mismatch, "2": mismatch}
```
