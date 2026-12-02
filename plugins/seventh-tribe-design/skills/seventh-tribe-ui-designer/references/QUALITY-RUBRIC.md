# 7th Tribe UI Quality Rubric

Score each dimension, then multiply its rating out of 5 by the indicated weight / 5. Total 100.

| Dimension | Weight | Review |
| --- | ---: | --- |
| Information architecture & hierarchy | 20 | Page objective, primary CTA, section roles, comprehension |
| Layout & spatial rhythm | 20 | Grid integrity, alignment, whitespace and responsive composition |
| Typography & readability | 15 | Type scale, line lengths, hierarchy, readability |
| Components & interaction quality | 15 | Consistent states, accessible controls, expected actions |
| Responsiveness | 15 | Small-screen order, touch, overflow, tablet adaptation |
| Accessibility & content truthfulness | 15 | Focus, labels, contrast, semantic markup, no invented claims |

**Mandatory pass/fail gate:** Unauthorized primary-brand, global font, or design token override = **FAIL**, irrespective of the score. Violating instructions or shipping broken controls also fails.

Ratings: 0 = absent/broken; 1 = major problems; 2 = inconsistent; 3 = acceptable; 4 = refined; 5 = consistently excellent.

## Review protocol

1. Collect before/after screenshots at representative widths where browser tooling exists. Do not claim screenshots were reviewed if not.
2. Inspect actual components and relevant design token provenance.
3. List specific issues with severity and affected location.
4. Correct the most damaging issues; rerun tests if possible.
5. Report numerical score with evidence, outstanding concerns, and the mandatory gate result.

Avoid self-awarding perfect scores on the basis of generated code alone.
