# Catalog V6 — Pattern A

Copy the [specification checkout](catalog-specs/METADATA.md), [backend checkout](backend-repo/ROADMAP.md), and [frontend checkout](frontend-repo/ROADMAP.md) to separate repository roots. The registry belongs in the specification checkout. Each execution checkout owns its roadmap and Changelog. The approval and release records refer to the imported V5 Git history using the `documentation-blueprint` repository ID.

Run the packaged initializer with `--adoption brownfield --mvp-mode enabled --topology multi_repo` from the specification checkout to install the single master under `docs/`. Existing registry and document contents are preserved. The execution checkouts already include their own roadmaps.

From the distributor root, validate the packaged example with all repository mappings supplied.

```console
python scripts/validate_blueprint.py example/pattern-a-multi-repo/catalog-specs/METADATA.md --checkout backend-repo=example/pattern-a-multi-repo/backend-repo --checkout frontend-repo=example/pattern-a-multi-repo/frontend-repo --checkout documentation-blueprint=.
```

With every checkout available, the validator gives exit `0`. A missing execution checkout gives exit `2`. A missing registered file inside an available checkout gives exit `1`.

The [approved MVP](catalog-specs/docs/mvp/MVP-001.md), [test evidence](catalog-specs/docs/VERIFICATION.md), and [deployment history](catalog-specs/docs/DEPLOYMENTS.md) illustrate the simulated maintenance and release path across the three repositories.
