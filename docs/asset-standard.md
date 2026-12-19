# Asset production standard

- Use glTF 2.0 binary (`.glb`) with embedded textures; +Y up, meters, logical origins and named articulated parts. Confirm forward direction against game transforms before release.
- Separate collision and gameplay logic from visual meshes. Export consistent pivots for animated components.
- Use mobile-first triangle targets: player 5–8k, regular enemy 2–4k, boss 8–15k, props 300–2k. These are starting budgets, not verified device limits.
- Prefer shared PBR materials, modest texture sizes (512–1024px initially) and emissive accents; avoid expensive transparent layers.
- Keep Sculta generation scripts, Blender files, editable textures, author/source information and export settings under `source/`. Use original or documented licensed assets only.
- Visual identity: obsidian stone, angular fractured surfaces, cyan/violet energy, readable silhouettes, fractured-white player accents and clearly distinguished hostile signals.
- Never modify gameplay collision shapes or timings solely to fit a new asset. Validate desktop and mobile performance, visibility, load failures and disposal in the actual game.
