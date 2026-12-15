---
document_id: FRD-001
document_type: frd
namespace: catalog
document_version: '1.2'
blueprint_version: 6
scope:
  kind: capability
  id: catalog::PC-001
contract_references:
- requirement: catalog::FR-002-03
  artifact: catalog::DBS-001
  revision: '2'
  object: catalog_category
  columns:
    category_id: INTEGER
    deleted_at: TEXT
- requirement: catalog::FR-002-03
  artifact: catalog::EAC-001
  revision: '2'
  operation: getCategory
---

# Catalog product management

### Feature: F-002 v1.0

#### FR-002-02: Pricing constraints

The system accepts only positive decimal base prices. Return `INVALID_PRICE` (HTTP 422) for a base price less than or equal to zero.

#### FR-002-03: Active category assignment

When a product is created or updated, its category must exist and must not be soft deleted. Otherwise return `CATEGORY_INACTIVE_OR_NOT_FOUND` (HTTP 422).

Read the [Catalog view](../../../docs/contracts/catalog-category.sql) for the local category ID and deletion state. For supplier-backed categories, use the [local supplier contract](../../../docs/contracts/supplier-category.yaml), where a non-null `archived_at` means the category is inactive. The [product capability](../../../docs/02_PRD.md) defines the user outcome.

### Feature: F-002 v1.1

Retains `FR-002-02` and `FR-002-03` from v1.0 and adds the following requirement.

#### FR-004: SKU whitespace normalization

Trim surrounding whitespace before applying the SKU format and uniqueness checks. For example, ` ABC-123 ` is evaluated as `ABC-123`.
