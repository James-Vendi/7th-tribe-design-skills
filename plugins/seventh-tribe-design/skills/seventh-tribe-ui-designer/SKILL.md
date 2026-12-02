---
name: seventh-tribe-ui-designer
description: Design, build, refine, or audit polished responsive web interfaces with editorial hierarchy, considered spacing, accessible interactions, and strong component consistency. First discover and respect existing project instructions, component libraries, primary brand colors, design tokens, and fonts. 7th Tribe brand defaults are optional fallbacks only. Use for landing pages, portfolios, dashboards, web apps, and UI quality reviews.
license: MIT
metadata:
  author: James Vendi Bitrus
  organization: 7th Tribe Designs
  author_linkedin: https://www.linkedin.com/in/jamesvendi/
  version: "1.1.0"
---

# 7th Tribe UI Designer

A design reasoning skill created by **James Vendi Bitrus** of **7th Tribe Designs**. Apply the discipline visible in the reference layouts: editorial simplicity, confident typography, coherent grids, consistent component treatment, generous whitespace, and useful interaction feedback. Do not reproduce the screenshots literally or invent client claims.

## Mandatory preflight — before any UI changes

**The host project's documented brand, colors, fonts, UI components, and styling rules take priority over the skill's preferences.** Read `references/PROJECT-COMPATIBILITY.md` first.

1. Locate applicable instruction files at repository root and every ancestor of the target: `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/`, IDE rules, README, style guides, design-system docs, and neighboring component patterns. Respect the host agent's rule precedence.
2. Inspect framework and styling configuration: package scripts, CSS/Tailwind themes, `@theme`, CSS custom properties, SCSS, `tokens.*`, theme provider, UI library, font imports, `next/font`, light/dark variants and components actually used.
3. Record the authoritative values for **primary color**, semantic colors, heading/body fonts, spacing, radii, buttons and forms. Look at both declarations and references; aliases may map to other tokens.
4. Briefly report the discovered primary/font, source paths, components to reuse and any genuinely missing tokens. If no tokens exist, say “not found”; do not assume.
5. Plan the page around the user's purpose, content, audience, main action, hierarchy and interactions. Prefer established components and utility classes.
6. Make scoped edits; examine the diff afterwards for any newly changed global typography, theme mappings or brand colors. Restore unintended changes.

### Authority order

1. System, developer and explicit current user instructions.
2. Applicable repository and directory rules.
3. Existing design-system definitions and implemented styling.
4. This skill's design craft, usability and accessibility guidance.
5. This skill's **optional, namespaced color/font fallbacks only when equivalent project values are absent**.

If the project is inconsistent, follow its specific applicable rule or preserve existing functioning behavior and explain the conflict. **Never decide to rebrand based only on “make it look premium” or “use the skill.”**

### Protected theme invariants

- Never overwrite or remap existing `--primary`, `--color-primary`, `--brand-primary`, `--font-sans`, `fontFamily`, global `font-family`, Tailwind primary mappings or equivalent brand tokens without **explicit authorization**.
- Do not import a new font or inject `:root`, `html`, `body`, `*` global styling into an established project.
- Use existing semantic aliases and components: shadcn, Tailwind, CSS modules, a proprietary library or whatever the repository uses.
- Preserve current light/dark theme behavior, accessible status colors and semantic roles.
- If an existing token has poor contrast, flag it and propose a specific scoped repair rather than silently changing brand-wide values.
- Only use `assets/tokens.css` when no corresponding project token exists. Its `.st-skill-surface` class is opt-in and must not be injected project-wide.

## Design process

Read `references/REFERENCE-MAP.md` and use patterns appropriate to the product. Follow this sequence:

1. **Understand:** Clarify or reasonably infer audience, product objective, content types, CTA, and feature priorities.
2. **Structure:** Define a coherent page map and grid with distinct section jobs. Avoid one card for every paragraph.
3. **Compose:** Use content-first editorial hierarchy, visual contrast, intentional alignment, purposeful whitespace and selective imagery.
4. **Implement:** Reuse the host's stack, UI components and tokens. Cover mobile/tablet/desktop and keyboard/mouse/touch.
5. **Verify:** Test content integrity, responsiveness, focus states, loading/empty/error/disabled states, accessible forms, and contrast.
6. **Audit:** Apply `references/QUALITY-RUBRIC.md`; identify problems and correct them. Do not claim browser verification without actually running it.

## Layout and composition

- Work within a coherent desktop container, approximately 1120–1280px when no host layout system exists; this is a starting recommendation, **not** a measured Figma token.
- Prefer consistent responsive gutters (about 20–24px mobile, 32–48px tablet, 48–80px desktop as suitable).
- Use a 12-column conceptual grid for desktop and 4-column for mobile; align cards and content to repeatable anchors.
- Establish an 8px-derived rhythm if the project lacks spacing tokens. Typical section breathing room: 88–136px desktop; 56–80px mobile, adjusted to content.
- Vary compositions intentionally: split editorial text sections, strong image-led work grids, divided tables, deliberate full-width moments. Avoid repetitive three-card sections.
- Control line lengths: body text should remain comfortable to scan; break headline lines by meaning.
- Keep nav compact and consistent, clear active state and single dominant action.

## Typography

- **Use the project's existing heading/body fonts and type components first.** If unbranded, default to a platform sans-serif or optional `Inter, system-ui, sans-serif` as a fallback, never as a forced import.
- Give hero headlines a clear hierarchy (roughly 48–72px desktop, 34–46px mobile where appropriate). Sections about 28–40px; body generally 15–17px desktop and 14–16px mobile unless requirements differ.
- Use readable body line-height (~1.5–1.7), compact but legible heading line-height (~1.05–1.18), and sparing letterspacing.
- Limit font-weight varieties; metadata can be quiet but must stay legible.

## Color, surfaces and imagery

- Apply the host's semantic colors even when they differ from the black/white reference designs. Never hardcode a monochrome palette over existing brand colors.
- Prefer restrained backgrounds, low-noise sections, purposeful light/dark contrast where the host theme supports it, subtle borders and moderate radii.
- Avoid generic glow, glassmorphism, over-rounded cards, irrelevant gradients and random decorations unless the user's brand deliberately uses them.
- Use authentic relevant media with clear rights and meaningful alt text. Do not invent awards, client logos, testimonial quotes, metrics, staff members or product results.
- Use cards when they meaningfully group interactive or comparative content; otherwise use layout and dividers.

## Components, UX and accessibility

- Buttons must have clear labels, meaningful actions, focus indicators and disabled/hover/loading states.
- Forms need persistent labels, required indicators, keyboard support, helpful errors and real success feedback. A visually finished inert form is unfinished.
- Price grids must be comparable and unambiguous; do not add invented business prices.
- Accordions and menus must disclose state, work with keyboard navigation and be robust on touch.
- Support WCAG-oriented contrast, semantic HTML, logical heading order, focus visibility, reduced motion and responsive content order.
- Prefer low-motion micro-interactions (around 150–300ms), never animations that hide essential content; respect `prefers-reduced-motion`.

## Constraints and handoff

Do not rewrite a working application wholesale, mutate global theme files to achieve aesthetic goals, install dependencies unnecessarily, or invent backend functionality. Prioritize the user's existing framework and architecture.

Before completion provide:
- Summary of changes and files touched.
- Host-project tokens and typography preserved (with provenance).
- Missing tokens/fallbacks used, if any.
- Verification performed and limitations.
- Any unresolved accessibility or UX issues.

## Reference material

- [Project compatibility and token precedence](references/PROJECT-COMPATIBILITY.md) — **mandatory**
- [Visual reference map](references/REFERENCE-MAP.md)
- [Visual QA rubric](references/QUALITY-RUBRIC.md)
- [Opt-in fallback tokens](assets/tokens.css)
- [Prompt examples](examples/PROMPTS.md)

**Maintainer:** James Vendi Bitrus · [LinkedIn](https://www.linkedin.com/in/jamesvendi/) · [GitHub](https://github.com/James-Vendi)
