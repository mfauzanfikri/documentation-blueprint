---
document_id: DEPLOYMENTS
document_type: deployment_history
namespace: catalog
document_version: "1.0"
blueprint_version: 6
---

# Monolith deployment history

Simulated installation history for a product with no MVP document. The [Changelog](../CHANGELOG.md) records both releases. The rollback restores the prior build and compatibility conditions as an additional event. Both installed states have [matching test evidence](VERIFICATION.md).

```yaml
events:
  - id: "monolith-production-initial"
    sequence: 2
    environment: "production"
    action: "deploy"
    state:
      builds:
        monolith: "catalog-monolith-ci-100"
      schema: "schema-1"
      config: "config-1"
  - id: "monolith-production-patch"
    sequence: 5
    environment: "production"
    action: "deploy"
    state:
      builds:
        monolith: "catalog-monolith-ci-122"
      schema: "schema-1"
      config: "config-1"
  - id: "monolith-production-rollback"
    sequence: 6
    environment: "production"
    action: "rollback"
    state:
      builds:
        monolith: "catalog-monolith-ci-100"
      schema: "schema-1"
      config: "config-1"
    restores: "monolith-production-initial"
```
