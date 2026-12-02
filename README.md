# 7th Tribe Design Skills

Open-source, project-aware design skills for AI coding agents. Created and maintained by **James Vendi Bitrus** of **7th Tribe Designs**.

**Author:** [James Vendi Bitrus](https://www.linkedin.com/in/jamesvendi/) · [GitHub](https://github.com/James-Vendi)

> Clean, intentional UI without taking over a project's brand.

## What it does

The **seventh-tribe-ui-designer** skill helps agents generate and refine polished, accessible, responsive interfaces using visual hierarchy, editorial composition, meaningful whitespace, thoughtful components, and careful responsive behavior.

**Project-first policy:** Existing design-system rules, primary colors, typography, theme tokens, and approved components are authoritative. 7th Tribe colors and fonts are optional fallbacks **only**. No unsolicited rebranding.

## Install

Using the Agent Skills CLI:

```bash
npx skills add James-Vendi/7th-tribe-design-skills --skill seventh-tribe-ui-designer
```

Or copy `skills/seventh-tribe-ui-designer` into your agent's skill directory (e.g. `.agents/skills/`, `.claude/skills/`, or `.cursor/skills/` as supported).

### Claude plugin marketplace

```text
/plugin marketplace add James-Vendi/7th-tribe-design-skills
/plugin install seventh-tribe-design@seventh-tribe-design-marketplace
```

Marketplace commands and third-party listings may change; consult your tool's current documentation. Being hosted on GitHub does not imply official marketplace approval.

## Use

Ask your agent:

```text
Use the seventh-tribe-ui-designer skill to improve this page.
FIRST inspect repository rules, existing CSS tokens, fonts, and components.
Preserve all established branding. Then implement and audit the UI.
```

For details see [SKILL.md](skills/seventh-tribe-ui-designer/SKILL.md), [project compatibility](skills/seventh-tribe-ui-designer/references/PROJECT-COMPATIBILITY.md), [design rubric](skills/seventh-tribe-ui-designer/references/QUALITY-RUBRIC.md), and [reference map](skills/seventh-tribe-ui-designer/references/REFERENCE-MAP.md).

## Development

```bash
python3 scripts/validate.py
```

Design references are written descriptions derived from James Vendi Bitrus's original Figma designs. The original screenshots are not redistributed in this repository pending image-rights review. No third-party photographs are bundled.

## License

MIT License. Copyright (c) 2026 James Vendi Bitrus. See [LICENSE](LICENSE).

## Maintainer

**James Vendi Bitrus** — 7th Tribe Designs  
LinkedIn: https://www.linkedin.com/in/jamesvendi/
