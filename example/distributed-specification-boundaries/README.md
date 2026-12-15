# Catalog V6 — Distributed specification boundaries

This example keeps the specification boundaries under `product-docs/` and uses shared backend and frontend execution boundaries. The [project registry](METADATA.md) resolves the active Catalog and Inventory artifacts. The [Catalog stories](product-docs/catalog/06_User_Stories.md) and [Inventory stories](product-docs/inventory/06_User_Stories.md) both use the local ID `US-001` and remain distinct through their namespaces.

[MVP-002](docs/mvp/MVP-002.md) selects `catalog::FR-004` and `inventory::FR-004` under the same delivery scope. The [shared backend roadmap](apps/backend/ROADMAP.md) assigns separate criteria to the two requirements. [MVP-001](docs/mvp/MVP-001.md) retains its approval and Git-pinned baseline.

Copy this example to the project root and run the packaged initializer there with `--adoption brownfield --mvp-mode enabled --topology monorepo` to install the master under `docs/`. Use the checkout containing the imported historical Git commits for `documentation-blueprint`.

```console
python scripts/validate_blueprint.py example/distributed-specification-boundaries/METADATA.md --checkout documentation-blueprint=.
```

The command above runs from the distributor root. Compatibility and deployment records are simulation data.
