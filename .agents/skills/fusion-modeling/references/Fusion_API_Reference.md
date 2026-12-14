# Fusion API Reference

The APIs below refer to Autodesk Fusion's Python runtime. The snippets are documentation-based examples. Run them through Fusion's Scripts and Add-Ins environment. Live execution on the target installation is pending.

## Choose the execution route

- **Desktop MCP.** Connect to the Autodesk Fusion MCP Server for actions in an open Fusion session. Discover tool definitions at connection time. Record the Fusion build, document, and operations demonstrated. Start with a scratch design, create simple geometry, read its dimensions, edit one driver, and measure the change. Use discovered tool schemas as written. [Desktop MCP server](https://help.autodesk.com/view/ADSKMCP/ENU/?guid=ADSKMCP_FusionDesktopMcp_autodesk_fusion_mcp_server_html) · [Connection instructions](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionDesktopMcp/files/ADSKMCP_FusionDesktopMcp_connecting_to_the_fusion_mcp_server_html.html)
- **Fusion Python.** Use `adsk.core` and `adsk.fusion` for methods exposed by the installed version. Confirm product and document identity before editing. Autodesk documents separate MCP offerings for design data and remote execution. Check the connected server's scope before making assumptions about access to the desktop design. [Autodesk Fusion MCP overview](https://help.autodesk.com/cloudhelp/ENU/Fusion-MCP/files/FMCP-OVERVIEW.htm)

## Reference map

| Task | API and implementation note |
|---|---|
| Units and expressions | Internal lengths are cm and angles are radians. `Point3D` and real-valued geometric inputs use internal units where documented. Use `ValueInput.createByString("12 mm")` for values or expressions where accepted. Use the design's units manager to evaluate and convert explicitly. [Units](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/Units_UM.htm) · [ValueInput](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/core_ValueInput_createByString.htm) |
| User parameters | `design.userParameters.add(name, valueInput, units, comment)`. On an existing model, look up by name and verify meaning and units before editing `.expression`. Prefer editing the named driver over replacing it. [UserParameters.add](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_UserParameters_add.htm) |
| Sketch dimensions | Set the driving dimension's parameter expression. Inspect `Sketch.isFullyConstrained` and confirm the profile domains before creating features. [Sketch dimensions](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_SketchDimensions.htm) · [Constraint status](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_Sketch_isFullyConstrained.htm) |
| Extrude and cut | Use `ExtrudeFeatures.createInput`, the extent definition for the intended mode, `setOneSideExtent` or the appropriate alternate setter, then `add`. Specify participating bodies when a cut could intersect unrelated bodies. `setDistanceExtent` is retired. [Extrude input](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_ExtrudeFeatureInput.htm) · [Autodesk extrude sample](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/ExtrudeFeatureSample_Sample.htm) |
| Entity selection | Resolve assembly proxies in the correct occurrence path. For persisted entity tokens use `Design.findEntityByToken`, check the returned entities, and revalidate semantics after topology changes. Avoid comparing token strings or selecting arbitrary profile/face indices in production workflows. [Token lookup](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_Design_findEntityByToken.htm) |
| Recompute and shape | `Design.computeAll()` reports compute completion. Check timeline feature health and diagnostic messages separately. Use `BRepBody.isSolid` as one check alongside geometry and fit inspection. [Compute](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_Design_computeAll.htm) · [Feature health](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_ExtrudeFeature.htm) · [Solid body](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_BRepBody_isSolid.htm) |
| Assembly interference | Build an `ObjectCollection` of bodies and/or occurrences in the top-level root context. Call `design.createInterferenceInput(entities)` and then `design.analyzeInterference(input)`. Confirm failure versus an empty result, and inspect intended contacts separately. See the docs for the direct-modeling restriction on creating interference bodies. [Input](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_Design_createInterferenceInput.htm) · [Analysis](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_Design_analyzeInterference.htm) |
| Export | Create export options with `design.exportManager` and pass them to `execute`. Inspect the return value and output file. Use STEP for geometric exchange and native Fusion data for the editable timeline. Check the archive behavior and linked dependencies for the actual assembly. [ExportManager](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_ExportManager.htm) |

## Scratch smoke test

This creates a fresh Fusion design and builds a fully constrained round pad. The proposed dimensions exercise parameter linking. Change the two user parameters in Fusion, measure the result, check feature health, and restore their initial expressions. The new document remains open for inspection.

```python
import adsk.core
import adsk.fusion


def run(context):
    app = adsk.core.Application.get()
    app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    design = adsk.fusion.Design.cast(app.activeProduct)
    if design is None:
        raise RuntimeError("The scratch document has no active Fusion design.")

    design.designType = adsk.fusion.DesignTypes.ParametricDesignType
    parameters = design.userParameters
    value = adsk.core.ValueInput.createByString
    parameters.add("pad_diameter", value("20 mm"), "mm", "Pad outer diameter")
    parameters.add("pad_height", value("6 mm"), "mm", "Pad extrusion height")

    component = design.rootComponent
    sketch = component.sketches.add(component.xYConstructionPlane)
    sketch.name = "Pad Profile"
    point = adsk.core.Point3D.create
    circle = sketch.sketchCurves.sketchCircles.addByCenterRadius(
        point(0, 0, 0), 1.0  # Initial radius in cm.
    )
    sketch.geometricConstraints.addCoincident(
        circle.centerSketchPoint, sketch.originPoint
    )
    diameter = sketch.sketchDimensions.addDiameterDimension(
        circle, point(1.5, 1.5, 0)
    )
    diameter.parameter.expression = "pad_diameter"
    if not sketch.isFullyConstrained or sketch.profiles.count != 1:
        raise RuntimeError("Expected one fully constrained pad profile.")

    extrudes = component.features.extrudeFeatures
    pad_input = extrudes.createInput(
        sketch.profiles.item(0),
        adsk.fusion.FeatureOperations.NewBodyFeatureOperation,
    )
    extent = adsk.fusion.DistanceExtentDefinition.create(value("pad_height"))
    if not pad_input.setOneSideExtent(
        extent, adsk.fusion.ExtentDirections.PositiveExtentDirection
    ):
        raise RuntimeError("Could not set the extrusion extent.")
    pad = extrudes.add(pad_input)
    pad.name = "Pad"
    if not design.computeAll():
        raise RuntimeError("Fusion recompute did not complete.")
    if pad.healthState != adsk.fusion.FeatureHealthStates.HealthyFeatureHealthState:
        raise RuntimeError(pad.errorOrWarningMessage or "Pad needs inspection.")
    if pad.bodies.count != 1 or not pad.bodies.item(0).isSolid:
        raise RuntimeError("Expected one solid pad body.")
```

After a failed call, inspect for partial creation before retrying. Report operation, inputs with units, active document and available diagnostics. Revalidate parameters, timeline and exports after any recovery.
