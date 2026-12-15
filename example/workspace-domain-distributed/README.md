# Catalog V6 — Domain-distributed workspace

This monorepo keeps Catalog and Inventory specifications in top-level domain folders. Shared product artifacts remain under `docs/`, and the [root registry](METADATA.md) locates both domains and their execution boundaries.

Compare the [Catalog FRD](catalog/frd/catalog.md) with the [Inventory FRD](inventory/frd/FRD-INV-001.md). Each domain defines `FR-004` under its own namespace. [MVP-002](docs/mvp/MVP-002.md) selects both qualified IDs, and the [shared backend roadmap](apps/backend/ROADMAP.md) assigns a separate criterion to each.

Copy this example to the project root and run the packaged initializer there with `--adoption brownfield --mvp-mode enabled --topology monorepo` to install the master under `docs/`. Use the checkout containing the imported historical Git commits for `documentation-blueprint`.

```console
python scripts/validate_blueprint.py example/workspace-domain-distributed/METADATA.md --checkout documentation-blueprint=.
```

The command above runs from the distributor root. Compatibility and deployment records are simulation data.
