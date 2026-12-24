# Build Anything

**Describe what you want to make. Let an AI agent engineer a practical path to build it.**

Build Anything is an open, tool-agnostic Agent Skill for coordinating physical-product creation: requirements, architecture, local sourcing, compatibility, engineering calculations, CAD, 3D printing, firmware, simulation, assembly, and validation.

## Status

**Experimental public release candidate.** This repository provides an engineering workflow and references. It does not itself bundle or install CAD software, supplier APIs, simulators, compilers, or hardware drivers. Actual capability depends on the AI client and tools installed by the user. Physical testing remains the builder's responsibility.

## Install the Build Anything skill

The skill follows the open [Agent Skills specification](https://agentskills.io/specification).

Copy the `build-anything/` folder into the skills directory recognized by your AI client. Common locations include:

| Client | Project-level location |
|---|---|
| Codex CLI | `.agents/skills/` or `~/.codex/skills/` |
| Claude Code | `.claude/skills/` |
| OpenCode | `.opencode/skill/` |
| Other compatible clients | Follow that client's Agent Skills documentation |

For example, in a project using `.agents/skills/`:

```bash
mkdir -p .agents/skills
cp -R build-anything .agents/skills/build-anything
```

Then ask your agent to use the `build-anything` skill to plan a physical project.

## Optional specialist modules

Install only what the task needs. Each upstream module has its own requirements and license.

```bash
# AI-assisted parametric CAD
npx skills add caid-technologies/OpenCAD

# Browse/select mechanical engineering skills
npx skills add BaratiLab/mechanical-engineering-skills

# Hardware CAD pipeline and multi-agent orchestration
npx skills add lukeoishi/engineering-agent-skills
```

For the complete BaratiLab library, use `--all`, but note that it may pull a substantial set of Python and external-tool dependencies:

```bash
npx skills add BaratiLab/mechanical-engineering-skills --all
```

See [`build-anything/references/external-modules-and-attribution.md`](build-anything/references/external-modules-and-attribution.md) for roles, authorship, licenses, and integration rules.

## Validate the package

Requires Python 3.10+; no third-party Python packages required.

```bash
python scripts/validate_skill.py
```

## Safety and honesty

The agent must distinguish documented, calculated, simulated, CAD-checked, slicer-checked, compiled, and physically tested results. Never treat unknown compatibility as a pass. Never label a design ready to build when critical checks remain unresolved.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Please include reproducible examples, tool versions, source evidence, and clear reports of what was actually tested.

## License

Build Anything-authored content is licensed under Apache-2.0. Third-party projects retain their own licenses; see `THIRD_PARTY_NOTICES.md`.
