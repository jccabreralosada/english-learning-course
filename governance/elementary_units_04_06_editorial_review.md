# Elementary Units 4–6 — integrated editorial review

Reviewed on 24 December 2026, on the second three-unit batch branch. Editorial review is not learner assessment or CEFR certification.

## Source and academic review

Reopened the original supplied Elementary fourth-edition contents image, page 2 (SHA-256 `feb79ca86e82fd60e5d5eca9723f1b6db9fece12e00d7b58702c43d3b41d7b65`). Checked indexed titles, pages, grammar, vocabulary, pronunciation and three follow-ups across textbook pages 30–52. Corrected 5A to “Vote for me!” (A is the lesson marker, not part of the title), including curriculum, navigation and public cross-links. The index supports topic scope only; explanations, examples, exercises, stories, visuals and oral tasks are independent. Retain the provisional A1 orientation, not a descriptor certification.

| Section | Integrated review and decision |
|---|---|
| 4A | Family relationships, singular and plural possession, whose questions; family diagram correctly identifies fictional relationships and has descriptive alt text. |
| 4B | Time/place and destination prepositions, daily-routine collocations, linked speech; distinguish at/in/to and common zero-preposition time phrases. |
| 4C | Frequency, months and adverb placement; clarify that not always does not entail that the event occurs sometimes, and align item 17 and its rationale. |
| Revise and Check 3–4 | Cumulative retrieval, reading, independent writing, conversation and remediation references; retain ungraded scope. |
| 5A | Can/can't with base forms, ability/request distinction, meaningful volunteer roles, sentence stress; correct source title across navigation. |
| 5B | Action in progress, spelling, questions and common stative verbs, noise phrases; clarify model questions about an independently invented person's action and location. |
| 5C | Routine versus current actions, weather vocabulary and natural usage; refine raining/rainy contrast so the prompt tests an explicitly ongoing action. |
| Practical English 3 | Clothes, fit, sizes, shop requests, price and stock chart; improve out-of-stock phrase completion and verify price arithmetic. |
| 6A | Object pronouns, clear antecedents, placement after verbs/prepositions, story and lost-property phrases; replace a reference to nonexistent underlining with explicit target phrase. |
| 6B | Like/enjoy + -ing, dates, ordinals, preferences and calendar; third Friday is 19 June in the fictional example. |
| 6C | Auxiliary choice, short answers, music vocabulary and opinions; clarify that Me too is a positive-agreement response in item 15. |
| Revise and Check 5–6 | Integrate units 5–6 with cumulative grammar, choices, calendar and opinions; maintain flexible oral and non-graded independent practice. |

All 12 exact-ID tutor sections retain sustained conversation, meaningful follow-ups, two to four corrections, reformulation, non-scored timing and a learner stop option. Extended the existing regression to cover both batches (24 activities). Official assessment and private records are unchanged.

## Technical checkpoint

Prior complete authored HEAD `ee0a34a28638463b806e0035dd6feeb4c8df4ac3`: [push quality](https://github.com/jccabreralosada/english-learning-course/actions/runs/51663138504), [PR quality](https://github.com/jccabreralosada/english-learning-course/actions/runs/51663143409), [Unit 1 visual](https://github.com/jccabreralosada/english-learning-course/actions/runs/51663143386) and [public UX](https://github.com/jccabreralosada/english-learning-course/actions/runs/51663143397) succeeded. Strict build ran in CI. Downloaded UX artifact 17799207471 matched SHA-256 `78767d4436cd8c78fa2f4e8f7e575dc0f1f3039d42e6f42228903f3961827923`: 42 pages × four view/theme combinations, 1,279 rendered article links/anchors, zero reported issues. Reviewed all twelve page-header captures in each combination and targeted teaching displays in desktop light and mobile dark (family map, frequency, volunteer chart, continuous timeline/live actions, routine diary, shop display, ordinal calendar, be/do chart and cumulative schedule); no apparent clipping or lost relationships. Representative 6A screenshot pixel samples yielded headline/body text contrast ratios of 4.92/8.92 in dark and 4.61/16.10 in light; this is a limited sample, not a comprehensive accessibility certification.

Local validator and 21 unit tests passed after the editorial corrections; the release gate must still reject every in-review lesson and follow-up. Keep the PR draft until the corrected HEAD passes the strict build and all relevant exact-HEAD workflows. After successful check, promote all twelve statuses in a controlled release candidate, pass gates again, make ready for review, verify protections and exact-head merge, then separately verify the Pages deployment and all twelve live paths. Do not begin Unit 7 until publication is confirmed.

### Review revision validated — release candidate

On 24 December 2026 the exact editorial review HEAD `7e504e2cd8a6e34fb8ed9e9d5d5df8ee1ae3f7d4` passed [push quality](https://github.com/jccabreralosada/english-learning-course/actions/runs/51671289643), [PR quality](https://github.com/jccabreralosada/english-learning-course/actions/runs/51671295035), [Unit 1 visual](https://github.com/jccabreralosada/english-learning-course/actions/runs/51671295020) and [public UX](https://github.com/jccabreralosada/english-learning-course/actions/runs/51671295012). The job steps confirm strict builds, unit tests, link/alt validation and browser QA. All nine lessons and three supplements are academically reviewed; synchronized publication metadata is now a release candidate. It must pass exact-HEAD CI and the non-draft publication gate before protected squash merge. This is not a deployment confirmation.
