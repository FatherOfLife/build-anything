# External modules, installation instructions, and attribution

Build Anything coordinates independent upstream Agent Skills. Install from original repositories; do not copy their source into this project by default.

## OpenCAD
- Repository: https://github.com/caid-technologies/Open-CAD
- Install skill:
  ```bash
  npx skills add caid-technologies/OpenCAD
  ```
- Upstream skill: `create-cad-files`.
- Role: parametric CAD generation, geometry execution, validation, and STEP/STL export where supported.
- Project: CAID Technologies.
- License: Apache-2.0.
- Upstream README: https://github.com/caid-technologies/Open-CAD

## Mechanical Engineering Skills
- Repository: https://github.com/BaratiLab/mechanical-engineering-skills
- Browse/select skills:
  ```bash
  npx skills add BaratiLab/mechanical-engineering-skills
  ```
- Install all (large dependency footprint; not recommended by default):
  ```bash
  npx skills add BaratiLab/mechanical-engineering-skills --all
  ```
- Relevant skill examples: `parametric-part-cad`, `machine-element-sizing`, `tolerance-stackup`, `quick-fea`, `material-selection`, `dfm-review`, `agentscad-fdm-dfam`.
- Role: engineering calculations, machine elements, tolerance analysis, FEA/CFD workflows, materials, additive manufacturing, and DFM.
- Authors credited upstream: Achuth Chandrasekhar, Jesse Barkley, Peter Pak, Rumi Loghmani, Srivathsan Badrinarayanan, Aakash Oza, and Amir Barati Farimani.
- License: MIT.
- Full catalogue and install documentation: https://github.com/BaratiLab/mechanical-engineering-skills

## Engineering Agent Skills
- Repository: https://github.com/lukeoishi/engineering-agent-skills
- Install:
  ```bash
  npx skills add lukeoishi/engineering-agent-skills
  ```
- Relevant skills: `hardware-cad-pipeline`, `agent-orchestration`.
- Role: concept-to-parametric-CAD pipeline, verified exports, and multi-agent coordination.
- Author/maintainer: Luke Oishi.
- License: PolyForm Noncommercial 1.0.0. Commercial use requires separate permission/license.
- Full instructions and license: https://github.com/lukeoishi/engineering-agent-skills

## Integration and attribution policy
- These are independent upstream projects; no endorsement, partnership, or contribution is implied.
- Preserve upstream copyright, author attribution, license files and notices.
- Build Anything's Apache-2.0 license applies only to Build Anything-authored files.
- Re-check upstream terms before installation, redistribution or deployment.
- Prefer installing upstream skills over copying their source.
- Record URL, commit/tag, license, install date, selected skill names and tool requirements for each installed dependency.
