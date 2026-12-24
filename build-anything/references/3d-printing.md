# Printer-aware CAD and additive manufacturing

## Printer profile

Verify:
- exact printer make/model and usable X/Y/Z build volume;
- nozzle diameter and practical line width;
- layer-height range;
- bed type and temperature limit;
- hotend temperature limit;
- enclosure/chamber;
- extruder type when flexible materials are involved;
- supported materials;
- slicer and version;
- calibrated dimensional accuracy, if known.

Do not assume a nominal advertised volume is fully usable.

## Material selection

Choose based on strength, stiffness, impact, heat deflection, layer adhesion, UV/moisture/chemical exposure, creep, flexibility, printer compatibility, and ventilation.

PLA is not automatically appropriate for outdoor, hot, or sustained-load parts. PETG, ABS/ASA, TPU, nylon, and composites have different process and safety requirements. Verify manufacturer material data and printer capability.

## Parametric CAD

Prefer editable FreeCAD/OpenSCAD or another open CAD source. Parameterize:
- overall dimensions;
- wall/rib thickness;
- hole and shaft sizes;
- clearances;
- fastener type;
- mounting patterns;
- split lines;
- printer limits.

Use explicit units, normally mm. Include regeneration instructions.

## Geometry and printability checks

Check:
- units, manifoldness, and bounding dimensions;
- build volume with margin;
- wall thickness versus extrusion width;
- bridges, overhangs and support accessibility;
- critical mating faces and support scars;
- hole undersizing and elephant's foot;
- material shrinkage/warping;
- orientation versus load direction and layer adhesion;
- fastener access, assembly and repair;
- thermal exposure and creep;
- print time and filament use if slicer output exists.

## Tolerances

There is no universal FDM clearance. Consider printer calibration, material, axis, orientation, slicer, line width, shrinkage, hole undersizing, and fit function.

If unknown, create a tolerance coupon containing several candidate hole/shaft or tab/slot clearances. Print it using the actual material and settings, measure it, then choose the fit. Do not commit to final mating parts based solely on guessed values.

## Strength

FDM parts are anisotropic. Orient critical load paths to avoid layer separation. Use ribs, fillets, gussets, adequate perimeters, and appropriate infill. Infill percentage does not replace sound wall and load-path design. Consider creep under sustained load.

## Evidence

- CAD export alone: not print validation.
- Slicer preview: evidence of toolpath/build-volume feasibility, not strength.
- Fit coupon: evidence for that printer/material/settings only.
- Physical load test: evidence only for the tested conditions.
