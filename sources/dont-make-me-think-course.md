---
title: "Don't Make Me Think: a flight-length course in simpler interfaces"
author: "Course synthesizing Steve Krug, Don Norman, Jakob Nielsen, Adam Wathan & Steve Schoger, Luke Wroblewski, Jon Yablonski, Alan Cooper, Susan Weinschenk and Jeff Johnson"
year: 2026
type: course
slug: dont-make-me-think-course
status: digested
learnings: [coding/frontend/emphasis-tokens, coding/frontend/show-data-freshness, coding/frontend/single-source-nav-titles, coding/frontend/utc-store-local-display, coding/frontend/ux-rules-in-components, design/copy/actionable-error-messages, design/copy/cut-happy-talk, design/copy/do-the-math-for-users, design/copy/labels-last-resort, design/errors/prevent-undo-confirm, design/errors/slips-vs-mistakes, design/errors/specific-confirmations, design/errors/test-live-distinct, design/forms/accept-any-formatting, design/forms/every-field-is-a-cost, design/forms/explain-why-you-ask, design/forms/labels-above-familiar-fields, design/forms/no-forced-accounts, design/forms/reservoir-of-goodwill, design/forms/validate-after-field, design/interaction/constraints-over-errors, design/interaction/feedback-for-slow-actions, design/interaction/show-consequence-before-commit, design/interaction/unambiguous-mapping, design/navigation/strong-current-location, design/navigation/title-matches-link, design/navigation/trunk-test, design/usability/count-hesitations, design/usability/fewer-unequal-choices, design/usability/follow-familiar-conventions, design/usability/perpetual-intermediates, design/usability/recognition-over-recall, design/usability/self-evident-first, design/usability/size-targets-by-importance, design/usability/three-second-visitor, design/usability/users-vocabulary, design/visual-hierarchy/emphasize-by-de-emphasizing, design/visual-hierarchy/feature-before-layout, design/visual-hierarchy/obvious-clickability, design/visual-hierarchy/one-primary-action]
---

# Don't Make Me Think (course): digest

## Why this source

A ten-chapter, roughly 45-minute course that condenses the core of usability practice: Krug's *Don't Make Me Think*, plus the psychology and design books behind it. It's a **secondary source**: each learning credits the original author, so digests of the primary books can later be added to the same learnings' `sources`. High trust for the principles. The course itself flags that several headline numbers come from small or single-company studies.

## Overview

The course opens with a public case (the 2020 Citibank/Revlon payment error), where trained reviewers approved a screen that never showed the consequence of their action. Its argument is that the discipline that prevents such failures fits in a handful of short books.

| Ch. | Big idea | Main originals |
|---|---|---|
| 1 | Self-evident beats self-explanatory; jargon is the usual cause | Krug |
| 2 | People scan, satisfice and muddle through; design for perpetual intermediates | Krug, Nielsen, Cooper |
| 3 | Count hesitations, not clicks; Hick, Fitts, Jakob, working memory | Krug, Yablonski, Weinschenk |
| 4 | Omit needless words; labels as a last resort; plain error messages | Krug, Wathan & Schoger, Nielsen |
| 5 | Visual hierarchy, billboard design, emphasize by de-emphasizing | Krug, Wathan & Schoger |
| 6 | Navigation and the trunk test; navigate by the user's nouns | Krug |
| 7 | Norman's toolkit: signifiers, mapping, feedback, constraints, conceptual models | Norman, Johnson |
| 8 | Slips vs mistakes; prevent, undo, confirm with specifics; test vs live | Norman, Nielsen |
| 9 | Forms, onboarding and the reservoir of goodwill | Spool, Baymard, Wroblewski, Krug |
| 10 | Usability testing: three users a month | Krug, Nielsen, Faulkner |

## Learnings extracted

| Learning | Title | Location |
|---|---|---|
| [`coding/frontend/emphasis-tokens`](../learnings/coding/frontend/emphasis-tokens.md) | Express text emphasis as a few semantic tokens | Ch. 3, 5–9 (applied) |
| [`coding/frontend/show-data-freshness`](../learnings/coding/frontend/show-data-freshness.md) | Show how fresh synced or cached data is | Ch. 3, 5–9 (applied) |
| [`coding/frontend/single-source-nav-titles`](../learnings/coding/frontend/single-source-nav-titles.md) | Derive nav labels and page titles from one source | Ch. 3, 5–9 (applied) |
| [`coding/frontend/utc-store-local-display`](../learnings/coding/frontend/utc-store-local-display.md) | Store times in UTC, display them in the viewer's time zone | Ch. 3, 5–9 (applied) |
| [`coding/frontend/ux-rules-in-components`](../learnings/coding/frontend/ux-rules-in-components.md) | Build UX rules into shared components | Ch. 3, 5–9 (applied) |
| [`design/copy/actionable-error-messages`](../learnings/design/copy/actionable-error-messages.md) | Error messages say what went wrong and how to fix it | Ch. 4 |
| [`design/copy/cut-happy-talk`](../learnings/design/copy/cut-happy-talk.md) | Cut happy talk and instructions | Ch. 4 |
| [`design/copy/do-the-math-for-users`](../learnings/design/copy/do-the-math-for-users.md) | Do the math for the user | Ch. 4 |
| [`design/copy/labels-last-resort`](../learnings/design/copy/labels-last-resort.md) | Use labels as a last resort | Ch. 4 |
| [`design/errors/prevent-undo-confirm`](../learnings/design/errors/prevent-undo-confirm.md) | Prevent, then undo, then confirm | Ch. 8 |
| [`design/errors/slips-vs-mistakes`](../learnings/design/errors/slips-vs-mistakes.md) | Slips and mistakes need different fixes | Ch. 8 |
| [`design/errors/specific-confirmations`](../learnings/design/errors/specific-confirmations.md) | Confirmations name the specific consequence | Ch. 8 |
| [`design/errors/test-live-distinct`](../learnings/design/errors/test-live-distinct.md) | Test and live modes must look physically different | Ch. 8 |
| [`design/forms/accept-any-formatting`](../learnings/design/forms/accept-any-formatting.md) | Accept any reasonable formatting | Ch. 9 |
| [`design/forms/every-field-is-a-cost`](../learnings/design/forms/every-field-is-a-cost.md) | Every form field is a cost; never ask for what you already know | Ch. 9 |
| [`design/forms/explain-why-you-ask`](../learnings/design/forms/explain-why-you-ask.md) | Explain sensitive fields, and show the payoff first | Ch. 9 |
| [`design/forms/labels-above-familiar-fields`](../learnings/design/forms/labels-above-familiar-fields.md) | Put labels above fields for familiar data | Ch. 9 |
| [`design/forms/no-forced-accounts`](../learnings/design/forms/no-forced-accounts.md) | Don't force account creation before value | Ch. 9 |
| [`design/forms/reservoir-of-goodwill`](../learnings/design/forms/reservoir-of-goodwill.md) | Protect the reservoir of goodwill | Ch. 9 |
| [`design/forms/validate-after-field`](../learnings/design/forms/validate-after-field.md) | Validate each field after it's completed | Ch. 9 |
| [`design/interaction/constraints-over-errors`](../learnings/design/interaction/constraints-over-errors.md) | Prefer constraints to error messages | Ch. 7 |
| [`design/interaction/feedback-for-slow-actions`](../learnings/design/interaction/feedback-for-slow-actions.md) | Give clear, informative feedback, especially for slow actions | Ch. 7 |
| [`design/interaction/show-consequence-before-commit`](../learnings/design/interaction/show-consequence-before-commit.md) | Show the consequence before commit | Ch. 7 |
| [`design/interaction/unambiguous-mapping`](../learnings/design/interaction/unambiguous-mapping.md) | Make controls map clearly to their effects | Ch. 7 |
| [`design/navigation/strong-current-location`](../learnings/design/navigation/strong-current-location.md) | Make "you are here" stronger than feels necessary | Ch. 6 |
| [`design/navigation/title-matches-link`](../learnings/design/navigation/title-matches-link.md) | Page titles match the link that led there | Ch. 6 |
| [`design/navigation/trunk-test`](../learnings/design/navigation/trunk-test.md) | Every page passes the trunk test | Ch. 6 |
| [`design/usability/count-hesitations`](../learnings/design/usability/count-hesitations.md) | Count hesitations, not clicks | Ch. 1–3 |
| [`design/usability/fewer-unequal-choices`](../learnings/design/usability/fewer-unequal-choices.md) | Offer fewer choices, and make them unequal | Ch. 1–3 |
| [`design/usability/follow-familiar-conventions`](../learnings/design/usability/follow-familiar-conventions.md) | Follow the conventions of the apps your users already use | Ch. 1–3 |
| [`design/usability/perpetual-intermediates`](../learnings/design/usability/perpetual-intermediates.md) | Design for perpetual intermediates | Ch. 1–3 |
| [`design/usability/recognition-over-recall`](../learnings/design/usability/recognition-over-recall.md) | Let people recognize, not remember | Ch. 1–3 |
| [`design/usability/self-evident-first`](../learnings/design/usability/self-evident-first.md) | Make screens self-evident; self-explanatory at minimum | Ch. 1–3 |
| [`design/usability/size-targets-by-importance`](../learnings/design/usability/size-targets-by-importance.md) | Size and place targets by importance and risk | Ch. 1–3 |
| [`design/usability/three-second-visitor`](../learnings/design/usability/three-second-visitor.md) | Design for a three-second, half-attentive visitor | Ch. 1–3 |
| [`design/usability/users-vocabulary`](../learnings/design/usability/users-vocabulary.md) | Use the user's vocabulary, not the system's | Ch. 1–3 |
| [`design/visual-hierarchy/emphasize-by-de-emphasizing`](../learnings/design/visual-hierarchy/emphasize-by-de-emphasizing.md) | Emphasize by de-emphasizing | Ch. 5 |
| [`design/visual-hierarchy/feature-before-layout`](../learnings/design/visual-hierarchy/feature-before-layout.md) | Design a feature before the layout | Ch. 5 |
| [`design/visual-hierarchy/obvious-clickability`](../learnings/design/visual-hierarchy/obvious-clickability.md) | Make clickable things unmistakably clickable | Ch. 5 |
| [`design/visual-hierarchy/one-primary-action`](../learnings/design/visual-hierarchy/one-primary-action.md) | One primary action per view | Ch. 5 |

The five `coding/frontend` learnings apply the course's design-system advice ("Try this Monday" sections) to implementation.

## Disagreements and caveats

- **Small studies, so treat the numbers as direction.** The inline-validation study had 22 participants. Spool's "$300 million button" is one practitioner's reported case. These are recorded in each learning's *When it doesn't apply* section, never as rules.
- **The F-pattern isn't a law.** It mostly appears when content lacks structure.
- **The Hawaii alert** may have been a mistake rather than a slip (the operator said he believed the threat was real), and the widely shared "screenshot" was a mock-up. The lessons still hold.
- **"Seven plus or minus two" is overstated.** Three or four items is the practical limit.

## Not extracted

- **Chapter 10 (usability testing)**: deliberately left out for now. No `design-usability-testing` skill yet. Revisit after reading *Rocket Surgery Made Easy*.
- **The course's running product examples**: replaced with neutral examples in every learning, so nothing points to a particular organization, product or community.
- **"Further reading" list**: candidates for primary digests: Krug (*Don't Make Me Think*, *Rocket Surgery Made Easy*), Norman (*The Design of Everyday Things*), Wathan & Schoger (*Refactoring UI*), Wroblewski (*Web Form Design*), Yablonski (*Laws of UX*), Johnson, Cooper, Weinschenk, and Nielsen's 10 heuristics.
