---
document_id: TECHNICAL-STANDARDS
document_type: technical_standards
namespace: catalog
document_version: "1.0"
blueprint_version: 6
status: active
---

# Catalog versioning policy

Use `vMAJOR.MINOR` for feature definitions and `MAJOR.MINOR.PATCH` for deployable boundaries. A backward-compatible addition to expected feature behavior increments the feature minor version. A breaking behavior change increments the feature major version. Editorial FRD changes affect only the document revision. A patch that restores the approved behavior retains the feature definition version.

The delivery scope owns target boundary versions. Catalogue rows mirror the relevant targets. During a prerelease, `1.2.0-beta.1` and `1.2.0-beta.2` are different build versions for target `1.2.0`. If the target is revised, retain the previous build identities and record the new target on the scope before updating the Catalogue rows.
