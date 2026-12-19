# Temporal Guardian — draft v0.1

Original Sculta 0.4.7 model. 58,092 bytes, 2,320 instanced triangles, 65 mesh instances, 17 unique meshes, 5 materials. Strict per-part geometry validation passed; Blender 5.3.1 imported all 65 meshes. Model centered on origin, with core, inner_ring, middle_ring and outer_ring groups for runtime articulation. Static model, no baked animations. The segmented rings are intentionally disconnected. In-game scale, visibility, material brightness, ring motion and mobile rendering performance remain untested. 65 mesh instances can incur many draw calls; consider merging by material per articulated group after visual review. Manifest remains planned pending integration and approval.

Preview: [isometric view](../previews/temporal-guardian-v01.png).
