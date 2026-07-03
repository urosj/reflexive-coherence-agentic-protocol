# Implementation Utilities

This directory is for focused implementation utility scripts that support the
protocol tooling without becoming protocol source material themselves.

Planned visualization utilities:

- `basin_visualize.py`
  - reads basin graph registries
  - emits a local animated lineage-inspection HTML file
  - does not mutate basin content
- `install_visualization_assets.py`
  - fetches pinned browser-side visualization assets
  - must not use `npm` or create `node_modules/`
  - writes only to ignored local vendor/cache paths

The source specification is:

- `implementation/specifications/basin-visualization.md`
