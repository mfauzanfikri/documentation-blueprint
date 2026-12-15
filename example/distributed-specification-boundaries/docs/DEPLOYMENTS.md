---
document_id: DEPLOYMENTS
document_type: deployment_history
namespace: catalog
document_version: "1.0"
blueprint_version: 6
---

# Catalog deployment history

A simulated sequence of events applied to staging and production. The [backend release](../apps/backend/CHANGELOG.md) and [frontend release](../apps/frontend/CHANGELOG.md) both exist before the production patch is deployed. The [test evidence](VERIFICATION.md) covers their combined build state.

| Event | Expected compatibility status | Reason |
| --- | --- | --- |
| production-initial | Verified | Initial pair matches both applicable criteria. |
| staging-next-beta | Unverified | The beta can run on staging while the installed production pair remains unchanged. |
| production-partial | Unverified | Only the backend was updated. The mixed pair has no applicable evidence. |
| production-complete | Verified | Both boundaries match the tested pair. |
| production-config-drift | Unverified | The build IDs are unchanged and the configuration differs. |
| production-schema-drift | Unverified | The build IDs are unchanged and the schema differs. |
| production-rollback | Verified | The event restores the initial builds, schema, and configuration. |

```yaml
events:
  - id: "production-initial"
    sequence: 2
    environment: "production"
    action: "deploy"
    state:
      builds:
        backend: "catalog-backend-ci-100"
        frontend: "catalog-frontend-ci-100"
      schema: "schema-1"
      config: "config-1"
  - id: "staging-next-beta"
    sequence: 3
    environment: "staging"
    action: "deploy"
    state:
      builds:
        backend: "catalog-backend-1.2.0-beta.2"
        frontend: "catalog-frontend-ci-100"
      schema: "schema-1"
      config: "config-1"
  - id: "production-partial"
    sequence: 5
    environment: "production"
    action: "deploy"
    state:
      builds:
        backend: "catalog-backend-ci-184"
        frontend: "catalog-frontend-ci-100"
      schema: "schema-1"
      config: "config-1"
  - id: "production-complete"
    sequence: 6
    environment: "production"
    action: "deploy"
    state:
      builds:
        backend: "catalog-backend-ci-184"
        frontend: "catalog-frontend-ci-109"
      schema: "schema-1"
      config: "config-1"
  - id: "production-config-drift"
    sequence: 7
    environment: "production"
    action: "deploy"
    state:
      builds:
        backend: "catalog-backend-ci-184"
        frontend: "catalog-frontend-ci-109"
      schema: "schema-1"
      config: "config-2"
  - id: "production-schema-drift"
    sequence: 8
    environment: "production"
    action: "deploy"
    state:
      builds:
        backend: "catalog-backend-ci-184"
        frontend: "catalog-frontend-ci-109"
      schema: "schema-2"
      config: "config-1"
  - id: "production-rollback"
    sequence: 9
    environment: "production"
    action: "rollback"
    state:
      builds:
        backend: "catalog-backend-ci-100"
        frontend: "catalog-frontend-ci-100"
      schema: "schema-1"
      config: "config-1"
    restores: "production-initial"
```
