# Safety, validation, and evidence

## Evidence labels
- `DOCUMENTED`: manufacturer/supplier documentation.
- `CALCULATED`: derived from stated inputs and formulas.
- `SIMULATED`: simulation only.
- `CAD-CHECKED`: geometry/dimensions checked in CAD.
- `SLICER-CHECKED`: sliced for stated printer/material.
- `COMPILED`: compiled for exact target.
- `PHYSICALLY TESTED`: built and tested with conditions recorded.
- `UNVERIFIED`: not independently confirmed.

Never claim a higher evidence level than actually achieved.

## Risk review
Consider electric shock, shorts, battery thermal runaway, heat/fire, pinch/crush, unintended motion, sharp edges, flying fragments, water near electronics, fumes, structural collapse, and hazardous materials.

For moving robots define safe test zone, reduced-speed first motion, emergency stop, power isolation, guarding/exclusion zone, and communication-loss behaviour.

## Escalation
Mains voltage, high-current batteries, high-force actuators, high-speed machinery, lasers, pressure vessels, heaters, hazardous chemicals, and life-critical systems require rated components and qualified review. Prefer low-voltage/current-limited/low-force prototypes for beginners.

## Stop conditions
Stop if critical ratings/pinouts cannot be verified, a safety feature is missing, a calculation exceeds a component limit, stability is uncertain, a printed part is relied upon for an unverified critical load, or unattended failure could cause harm.

Never bypass safety interlocks. Do not design weapons or covert surveillance devices.
