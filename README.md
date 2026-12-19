# CHRONOFRACTURE — Asset Library

Original assets for the temporal action-puzzle game. Keep editable source in `source/` and browser-ready exports in `assets/`.

## Integration

Public base URL:

`https://raw.githubusercontent.com/MrPicklecopter/chronofracture-assets/main/assets/`

The current game export exposes `configureAssetRepository(baseUrl)` and `window.__CHRONO_ASSET_BASE_URL__` in `assets.ts`. Its existing paths are preserved in `asset-manifest.json`. The inventory is a production planning document, not a runtime manifest consumed by the current game.

Do not enable a global base URL until published assets and missing-file fallbacks are tested. Missing files must not trigger repeated fetches. For releases, pin a commit SHA instead of `main`. Enemy/player model loading and GLB integration need implementation in the game. Use procedural models until assets are loaded successfully.

## First milestone

1. Build the Rift Portal and Temporal Guardian in Sculta; save source scripts.
2. Export self-contained GLB files at the paths listed in the manifest.
3. Validate scale, origin, silhouette, mesh names, triangle count and materials.
4. Test public URL loading and failure fallback on Playground before expanding the asset pack.
5. Update manifest status to `ready` only after validation.

See `docs/asset-standard.md` for production conventions. No finished art or models are included yet. Do not add third-party assets without documenting rights and attribution. Public access is not a blanket license to reuse this artwork; licensing remains for the owner to decide.
