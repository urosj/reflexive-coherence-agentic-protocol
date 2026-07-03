# Implementation Utilities

This directory is for focused implementation utility scripts that support the
protocol tooling without becoming protocol source material themselves.

Visualization utilities:

- `basin_visualize.py`
  - reads basin graph registries
  - emits a local animated lineage-inspection HTML file
  - can dump normalized graph and event JSON for review
  - does not mutate basin content
- `install_visualization_assets.py`
  - fetches pinned browser-side visualization assets
  - must not use `npm` or create `node_modules/`
  - writes only to ignored local vendor/cache paths

Example extraction and HTML render:

- `python3 implementation/src/utils/basin_visualize.py experiments/drafts/2026-07-02-RCDProtocolV5Scoping --recursive --output /tmp/v5-lineage.html --d3-url https://cdn.jsdelivr.net/npm/d3@7.9.0/dist/d3.min.js`

For normal local use, install D3 into the ignored local vendor cache first and
pass `--d3-path implementation/vendor/d3/d3.v7.min.js`.

The source specification is:

- `implementation/specifications/basin-visualization.md`
