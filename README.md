# Mechanical Design Calcs

**Hand calculations and design checks done properly: stress, fatigue, buckling, bolts, welds, bearings, tolerances and GD&T, materials, DFMA and FMEA.**

A [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
(Mechanical engineering). Built from current primary sources — standards bodies, official documentation,
peer-reviewed research and recognised practitioners — and checked in December 2026.
Time-sensitive facts are dated inside the files; re-verify anything you rely on.

Preliminary engineering estimates only. Safety-critical items need the governing code and a qualified engineer's sign-off.

## What's inside

```
mech-design-calcs/
├── SKILL.md        # when to use it, method, rules (loaded first)
├── scripts/        # small standard-library Python calculators (run with --help)
└── references/     # detailed reference files, loaded only when needed
```

| File | Contents |
|---|---|
| `references/calc-method.md` | Hand-calculation method |
| `references/calc-sheet-template.md` | Calc sheet template |
| `references/dfma.md` | Design for manufacture and assembly (DFMA) |
| `references/fatigue.md` | Fatigue (stress-life approach) |
| `references/fmea.md` | FMEA (AIAG & VDA Handbook, 1st ed., June 2019) |
| `references/formulas-statics-strength.md` | Strength and stiffness formulas |
| `references/joints-bolts-welds.md` | Bolts, welds, keys |
| `references/materials-selection.md` | Materials selection (Ashby method) |
| `references/shafts-bearings-gears.md` | Shafts, bearings, gears |
| `references/sources.md` | Sources |
| `references/thermo-fluids-quick.md` | Quick thermal and fluids checks |
| `references/tolerancing-gdt.md` | Fits, tolerance stacks, GD&T |
| `references/units.md` | Units |

| Script | What it does |
|---|---|
| `scripts/bearing_life.py` | Rolling bearing basic rating life L10 (ISO 281 basic formula, no life-modification factors). |
| `scripts/euler_buckling.py` | Euler critical buckling load for a column, with a check that elastic buckling applies. |
| `scripts/shaft_torsion.py` | Solid round shaft: torsional shear, bending stress, von Mises and safety factor on yield. |
| `scripts/unit_convert.py` | Convert common engineering units: stress, force, torque, length, pressure, power, energy. |

Every script uses only the Python standard library, makes no network calls and has a `--selftest` flag.

## Install

**Claude Code (all projects)**
```bash
git clone https://github.com/SaifMHAlrefay/mech-design-calcs ~/.claude/skills/mech-design-calcs
```

**Claude Code (one project)**
```bash
git clone https://github.com/SaifMHAlrefay/mech-design-calcs .claude/skills/mech-design-calcs
```

**Claude.ai / Claude desktop app**: download [`dist/mech-design-calcs.skill`](dist/mech-design-calcs.skill) (a ready-made
skill package) and upload it under Settings → Capabilities → Skills (the exact menu may change).

## Example prompts

> Will this 20 mm shaft survive 200 N·m of torque?

> Check my fatigue calculation for this bracket.

> Do a worst-case and RSS tolerance stack for this assembly.

> Which material is lightest for a stiff beam?

> Run an FMEA on this pump mounting design.

## Sources

Every claim traces to `references/sources.md`. Corrections and updates are welcome via issues
or pull requests.

## License

MIT © 2026 SaifMHAlrefay
