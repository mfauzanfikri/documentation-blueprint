-- Owner: Catalog Data team.
-- Source: synthetic SQLite projection for the Catalog backend.
-- Contract: catalog::DBS-001 revision 1, consumed view catalog_category.
-- category_id identifies a category; a NULL deleted_at denotes a non-deleted category.
CREATE TABLE category (
    category_id INTEGER PRIMARY KEY,
    deleted_at TEXT
);

CREATE VIEW catalog_category AS
SELECT category_id, deleted_at
FROM category;
