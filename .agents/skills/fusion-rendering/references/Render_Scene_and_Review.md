# Scene setup and image review

Open this reference when choosing views, light, finish, or delivery settings for a finished Fusion model.

## Choose views by purpose

| Purpose | Camera and framing | What to check |
|---|---|---|
| Product hero | Three-quarter perspective. Start around 70–100 mm as a proposed studio range, then judge the proportions and reframe by changing camera distance. Keep the object comfortably inside the intended crop. | Main form reads at thumbnail scale. Functional controls and the important seam or opening are visible. |
| Design review | Orthographic front, rear, side, or top views as appropriate. Hold scale and margins constant when comparing variants. | Critical edges and interfaces stay visible. Disable depth of field for review views. Use dimensions from CAD or a drawing when exact measurements are needed. |
| Finish comparison | Reuse the same camera, illumination, exposure and product pose. Change only the intended appearances. | Equivalent regions remain readable. Reflectance and texture changes are visible without lighting and pose becoming confounding variables. |
| Assembly explanation | If requested, make an isolated, sectioned or exploded view only through a verified representation. Keep the original revision available. | Maintain part identity, indicate the view is exploded or cut away, and preserve the assembly order and intended mating relationships. |

## Make surfaces and features readable

- **Finish.** Apply appearance at the component or body level and reserve face overrides for genuinely distinct finishes. Check variation and texture scale at close range. Keep physical material assignments intact. [Fusion materials and appearances](https://help.autodesk.com/cloudhelp/ENU/Fusion-Render/files/RND-MATS-APPEARANCES.htm)
- **Lighting.** Start with a neutral studio environment and rotate it until broad highlights describe the curves and seams. Check both dark and glossy regions. Adjust exposure and environment brightness deliberately. For dark products, use a contrasting background and light that separates the silhouette. Inspect surfaces for clipped highlights or lost detail. [Fusion scene settings](https://help.autodesk.com/cloudhelp/ENU/Fusion-Render/files/GUID-5646B2CB-0156-431C-B642-BCFEBEA5722B.htm)
- **Ground and background.** Use a subtle contact shadow for the studio view where it supports the product. Check for floating feet, an intersecting ground plane, and reflections that compete with the product. When delivering transparent PNG, inspect its alpha against light and dark backgrounds and check the requested shadow treatment.
- **Speaker example.** Frame the driver grille and controls in the hero, then show the port and fasteners in a dedicated rear view if present. A grille pattern should represent modeled openings or an explicitly labeled appearance approximation. Use a separate technical view when the interior matters.

## Check the deliverable

Review the image at thumbnail scale and at 100% for legibility, crop, seams, texture repetition, aliasing, visible construction geometry and incorrect appearances. Raise quality or refine the scene only when the preview shows a need. For web stills, use PNG for lossless output or alpha and JPEG where smaller opaque files are preferred. An appropriate name is `speaker_r03_rear_2000px.png`. Record view, design revision, finishes, environment, camera, output size and whether the image is a final local render or a viewport preview. A render can document visible design choices. Use separate CAD checks and analysis for fit and physical performance.
