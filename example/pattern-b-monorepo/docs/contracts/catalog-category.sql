-- Owner: Catalog Data team.
-- Source: synthetic SQLite projection for the Catalog backend.
-- Contract: catalog::DBS-001 revision 2, consumed view catalog_category.
-- category_id identifies a category; a NULL deleted_at denotes a non-deleted category.
CREATE TABLE category (
    category_id INTEGER PRIMARY KEY,
    deleted_at TEXT,
    status TEXT NOT NULL
);

CREATE VIEW catalog_category AS
SELECT category_id, deleted_at, status
FROM category;
