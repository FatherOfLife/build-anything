# Compatibility engineering

Every critical interface must be represented as a compatibility edge with `PASS`, `FAIL`, or `UNKNOWN`.

## Electrical
Verify voltage ranges, logic thresholds, continuous/peak/startup/stall currents, polarity, pinout, connector ratings, wire ratings, regulator capacity, thermal dissipation, grounding/isolation, pull-ups, termination, bus addresses, protocol and protection.

## Mechanical
Verify dimensions and tolerances, mounting patterns, threads, shafts, bearings, coupling, clearances, collision envelopes, load paths, torque, bending, vibration, stability, wear, temperature and material suitability.

## Software
Verify exact processor/board revision, architecture, framework, SDK, library versions, licensing, pin multiplexing, memory, timing, peripheral availability, protocol and data format.

## Manufacturing
Verify printer/work-area constraints, material/process compatibility, tool access, assembly sequence, serviceability, replacement availability and fabrication tolerances.

## Tolerance stack-up
A dimensional interface is not exact. Consider:
- component manufacturing tolerances;
- printed-part dimensional error;
- shrinkage and warping;
- assembly alignment;
- thermal expansion;
- wear and deformation.

For worst-case stack-up, add absolute tolerances. Root-sum-square is appropriate only when statistical independence and distributions are justified. State which method is used.

## Margins
Choose margins based on input uncertainty, material data, duty cycle, temperature, manufacturing variation, and failure consequences. Do not apply one arbitrary percentage to all dimensions, currents, loads, or power supplies.

## Unknown critical values
Search primary documentation, measure, create a test coupon, ask the user, or select a documented alternative. Unknown is never compatible by default.
