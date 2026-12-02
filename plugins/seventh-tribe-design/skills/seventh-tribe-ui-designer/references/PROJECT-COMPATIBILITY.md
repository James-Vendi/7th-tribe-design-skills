# Project compatibility policy (mandatory)

## Prime directive

Existing repository rules, brand assets, component systems, primary palette, and typography are the source of truth. The 7th Tribe Design Skill is a **craft and composition layer**, not a replacement theme.

## Discovery checklist

- Identify target directory and find scoped `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/`, `README.md`, design-system rules and component guidelines in relevant ancestors.
- Inspect `package.json`, theme/provider files, CSS globals, CSS modules, Tailwind config/`@theme`, `tokens.*`, SCSS, `next/font`, font imports, and root component styles.
- Trace the source of semantic tokens through aliases. Document actual primary, background, foreground, surface, muted, border, focus ring and status colors.
- Trace actual heading and body font registrations and mappings.
- Identify shared Button/Input/Text, layout primitives, and their permitted variants.
- Check color scheme support and existing responsive conventions.

## Precedence matrix

| Source | Authority |
| --- | --- |
| Explicit user instruction and higher-priority rules | Must follow |
| Applicable directory/agent rules | Must follow |
| Existing project design system and components | Must preserve |
| 7th Tribe layout/typography craft | Apply where compatible |
| 7th Tribe fallback colors/fonts | Only when project values are missing |

## Required compatibility note (before implementing)

```text
Target:
Project instructions:
Primary color/token and source:
Heading/body font and source:
Established components:
Theme/light-dark setup:
Missing values (if any):
Fallbacks planned (if any):
Protected files/tokens:
```

## Forbidden without explicit instruction

- Changing `--primary`, `--color-primary`, theme primary mappings, or global typography.
- Introducing `body`, `html`, `:root`, or `*` overrides.
- Unrequested font package installation or Google Font imports.
- Replacing a project UI library because an alternative seems cleaner.
- Breaking theme switching or reducing contrast to imitate screenshots.

## Allowed

- Improve grid, whitespace, responsive layout, hierarchy and interaction state using existing tokens.
- Add **scoped** component styles using existing semantic aliases.
- Where a required role truly lacks a token, use a host-compatible local default or namespaced `--st-*` fallback **only for that role**.
- For brand-new, unbranded projects, use replaceable optional fallback values and document them.

## Post-change verification

Inspect `git diff` for theme/token changes. Confirm primary colors, font stacks, and dark/light mappings remain unchanged. Revisit all interactive states and accessible contrast. If a change is authorized, state exactly what was changed and why.

When a repository's instructions conflict, select the most specific applicable higher-priority rule. If still ambiguous, retain existing behavior and report the conflict.
