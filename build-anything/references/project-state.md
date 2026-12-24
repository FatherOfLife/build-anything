# Canonical project state

Maintain one structured project state. Update it after every material design decision.

Recommended fields:

```yaml
project:
  name:
  revision:
  status: intake | design | sourcing | verification | buildable_with_conditions | ready_to_build | prototype_only | blocked
  goal:
  user_region:
  currency:
  budget:
  skill_level:
  tools_owned: []
  existing_parts: []

requirements:
  - id:
    description:
    priority: MUST | SHOULD | COULD
    target:
    acceptance_test:
    verification_status: UNKNOWN

architecture:
  selected:
  alternatives_considered: []
  rationale:

subsystems:
  - id:
    function:
    components: []
    interfaces: []

components:
  - id:
    manufacturer:
    exact_model:
    quantity:
    source_url:
    price:
    currency:
    stock_status:
    datasheet_url:
    critical_specs: {}
    evidence: DOCUMENTED | UNVERIFIED

compatibility:
  - from:
    to:
    interface:
    status: PASS | FAIL | UNKNOWN
    evidence:
    notes:

fabrication:
  printer_profile:
  materials: []
  cad_source_files: []
  export_files: []
  fit_tests: []
  validation_status: UNKNOWN

software:
  target_hardware:
  dependencies: []
  source_files: []
  compile_status: UNKNOWN

verification:
  calculations: []
  simulations: []
  tests: []
  unresolved_risks: []

change_log:
  - revision:
    change:
    reason:
    affected_artifacts: []
    rerun_checks: []
```

Do not store sensitive personal data that is not required for the build. Prefer city/region over a street address.
