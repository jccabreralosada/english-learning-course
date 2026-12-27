# Elementary Units 7–9 — integrated editorial review

Reviewed 27 December 2026 on the third Elementary batch feature branch. This is editorial quality assurance, not learner assessment or CEFR certification.

## Sources and academic review

Rechecked the supplied Elementary fourth-edition contents page 3, SHA-256 `9eee12479e1df508214f9f2c49a74869f5eeb9ff5dd772f2f65321a552b90373`, against the batch source plan and registered topics, pages and source references. The nine lessons and three follow-ups match the indexed sequence on pages 54–76; Revise and Check confirms placement and label only. Practical English 4 and 5 have independent pronunciation targets, not attributed to the index. No textbook teaching text, pictures or exercises are reproduced. Provisional A1 orientation is unchanged; no new CEFR certification.

| Section | Integrated review and decision |
|---|---|
| 7A | Past be subject agreement, state versus action, negative and question forms, pronoun shift, word formation and photos; past facts do not imply present facts. |
| 7B | Regular verb spelling, did + base, time versus duration, 2:25 to 2:40 timeline (15 minutes); clarify that planed is the past of a different verb, not plan. |
| 7C | Affirmative irregular forms, ordinary subject versus object questions, go/have/get meanings and change-of-plan story; event timing and collocations agree. |
| Practical English 4 | Route map and description agree: north on Pine Street, west on Oak Street, library on right; east turn leads to café on left. Clarification and role reversal are retained. |
| 8A | The fictional missing-notebook scenario teaches mixed past forms and reporting; distinguish memory, observation, evidence and unknown identity. No real crime or violence detail. |
| 8B | Existential agreement versus location and possession, some/any, zero versus exact quantity, household objects; clarify that the two main upstairs rooms are in addition to the bathroom. |
| 8C | Past existence versus movement and location; diagram agrees with bag on table, box under it, chair next to it, path through doorway. Accept on/onto and contextually valid alternatives. |
| Revise and Check 7–8 | Mixed retrieval of past states/actions, existential patterns, directions and evidence. Correct the guided writing model: Rosa's location is stated, the library's quietness is not. The task now explicitly requires stated information, not guesses. |
| 9A | Countability depends on sense; portions, generic and specific nouns, some/any offers and requests. Refine bilingual a/an explanation and matching Quick Reference: a singular item need not be unknown to the speaker; it is not presented as already identified to the listener. |
| 9B | Quantity versus count, agreement with container nouns and contextual quantifiers. Full 500 mL bottles × 4 = 2 L; full 1 L cartons × 2 = 2 L; six more cups needed. Open tea box does not establish amount remaining. |
| 9C | Comparative forms, like-for-like comparison, numerical words, plausible versus established facts. Library differences 2,700 visits, 16,000 books, 1 km and $5 correctly computed; visits need not mean unique visitors. |
| Practical English 5 | Menu terms, serving countability, polite requests and repairs. Verified final fictional total $23.50, alternative $24.00; included side is not charged twice. Availability and requested changes are not assumed. |

All sections include original ungraded practice with reasons and alternatives, guided and independent writing with self-checks, and exact-ID oral practice. Existing sustained-interaction regression covers the later authored lessons and supplements; the 12 new protocols retain flexible timing, 2–4 corrections, reformulation, a stop option, non-graded practice and no mandatory IPA. Existing tests and official assessment are unchanged. The supplementary prerequisite schema uses main-lesson IDs; Practical English 4 is also linked in the Units 7–8 review itself.

## Technical checkpoint

Last complete authored HEAD `de995c16ac0ab630c30466322147b9bf47ef0e33`: [push quality](https://github.com/jccabreralosada/english-learning-course/actions/runs/52057660692), [PR quality](https://github.com/jccabreralosada/english-learning-course/actions/runs/52057664417), [Unit 1 visual pilot](https://github.com/jccabreralosada/english-learning-course/actions/runs/52057664419), [public UX](https://github.com/jccabreralosada/english-learning-course/actions/runs/52057664414) succeeded. UX artifact 17955381436 verified SHA-256 `b30d1ac20f4dad37ab9a1ae2821283271bc126e63ff367e887666fc39b201fad`: 54 pages, 216 viewport/theme checks, 1,947 rendered article links/anchors, zero reported problems. Inspected the twelve page-header screenshots in all four desktop/mobile light/dark combinations, and all twelve targeted teaching visuals in desktop light and mobile dark (timelines, directions, room position/movement, inventories, comparison and menu); no apparent clipping or lost relationships in those captures. This is not a comprehensive accessibility certification.

After the corrections, the local structural validator, all 22 existing unit tests and Python compilation of the public UX audit passed. The release gate rejected exactly nine lessons and three supplements in review (expected). MkDocs is not installed locally, so strict build and rendered UX must be rerun in CI on this corrected HEAD. Keep the PR as draft until the corrected revision is green. Only then synchronize published metadata, revalidate the release candidate, check Ready/mergeability/protections/exact HEAD, squash merge and separately verify Pages and the twelve live paths. Do not start Units 10–12 before verified publication.

### Review revision validated — release candidate

On 27 December 2026 the exact editorial review HEAD `60e965f52e8e854295fd0248b0e05ecf1ef8cfcf` passed [push quality](https://github.com/jccabreralosada/english-learning-course/actions/runs/52063946939), [PR quality](https://github.com/jccabreralosada/english-learning-course/actions/runs/52063951526), [Unit 1 visual](https://github.com/jccabreralosada/english-learning-course/actions/runs/52063951515) and [public UX](https://github.com/jccabreralosada/english-learning-course/actions/runs/52063951523). Job steps confirm strict builds, unit tests, link/alt checks and browser QA. The academic and technical review of nine lessons and three supplements is complete. Synchronized publication metadata is now a release candidate, not a deployment confirmation. Exact-HEAD CI and the non-draft publication gate must pass before protected squash merge.
