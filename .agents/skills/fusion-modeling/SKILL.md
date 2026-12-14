---
name: fusion-modeling
description: Guide parametric Autodesk Fusion projects from a product brief through Assembly Catalog selection, sketch or freeform input, CAD construction, and validation. Use for mechanical design, enclosures, manufacturability, and Autodesk Fusion Gallery reference retrieval.
---

# Fusion modeling

Follow the sequence in [Modeling Workflow](references/Modeling_Workflow.md).

1. **Start with the brief.** When a new modeling job has no brief, ask “What are you trying to model, and what does it need to do or fit?” Reuse details already supplied.
2. **Search for references before requesting design inputs.** Check the full local Assembly Catalog when accessible. Search the product and its component features. Return up to three references with batch, ID, feature to study, files and archive link as needed. Use the starter shortlist when it is the available source and disclose its coverage. Follow Autodesk's non-commercial research terms. If no suitable candidate is found, continue with the brief.
3. **Ask for a sketch or an existing Fusion freeform model.** Use whichever the user already supplied. Establish scale and constraints from the sketch, or identify the freeform input's important surfaces, sections, and interfaces. Rebuild every final surface with parameter-driven features in a separate design. Stop and explain any blocker. Use non-parametric final geometry only when explicitly requested for a quick freeform or shape-only model.
4. **Build and inspect in Fusion.** Plan components, datums, constraints, drivers and features. Apply [Modeling Standards](references/Modeling_Standards.md), [Engineering Design Patterns](references/Engineering_Design_Patterns.md), and [Manufacturing Guidelines](references/Manufacturing_Guidelines.md). Confirm the live MCP capabilities or use the [API reference](references/Fusion_API_Reference.md) for a local Python route. Without live execution, deliver a plan or script with runtime checks pending.
5. **Validate and hand off.** Use the [Validation Checklist](references/Validation_Checklist.md) and report the editable scope, evidence, pending checks, and available native and exchange files.

Use the [Reference Library Index](references/Reference_Library_Index.json) for source scope, licensing and verification status.
