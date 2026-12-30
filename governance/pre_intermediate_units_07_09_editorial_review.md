# Pre-intermediate Units 7–9 — integrated editorial review

## Review status — 29 December 2026

Draft PR #14, branch feature/pre-intermediate-units-07-09. All nine lessons and three supplements have been authored. The incremental academic and visual review history is recorded in the [source plan](pre_intermediate_units_07_09_source_plan.md). This is a material review, not an assessment of a learner.

- [x] Unit 7: 7A–7C and Practical English 4.
- [x] Unit 8: 8A–8C and Revise and Check 7–8.
- [x] Unit 9: 9A–9C and Practical English 5.
- [x] Integrated academic review, source crosswalk, prerequisite sequence, six skill coverage and navigation.
- [x] Exact corrected draft HEAD quality, strict build, visual and UX checks (including the repaired mobile direction map).
- [x] Synchronize all twelve records to published; local release gate.
- [ ] Ready-state exact HEAD green Actions and protected squash merge.
- [ ] Pages workflow at merge revision and live URLs/content verified.

## Sources and boundaries

The original private contents p. 3 (textbook starting pages 54–76) was directly checked for each section during authoring. Reconfirmed the supplied p. 3 fingerprint 493cd51c7a96ebecdd86019ea00176d616b8e11d5fd6613965a30eeef4d21831 and p. 2 fingerprint c3fa18b2a937a2f6140df63aff1ee8d29070d5fa63fdadc3bdd5f243547a1be9. The source plan documents topic-level confirmation and gaps: exact small vowel symbols in 8A and 9C not verified; separate pronunciation topics for the practical episodes not shown; review section label and placement only. Nine main lessons have no verified CEFR mapping. The practice content, examples and instructional visuals are original teaching extensions, not textbook bank content. The pharmacy episode is linguistic practice, with no treatment advice or request for actual health data.

## Academic review

The progression links infinitive and gerund patterns to advice and obligations, real future possibilities to hypothetical situations, and present perfect duration to biography time frames. The sequence builds on earlier material rather than assuming future units. Incremental reviews included answer explanations, contextual alternatives, Writing, and all four visual modes where the gate succeeded.

| Page | Academic review focus |
|---|---|
| 7A | Purpose versus verb-complement infinitives, adjective patterns, negative scope, initial questions; first-day preparation board and writing. 20 grammar and 16 vocabulary items; corrected collocation alternative make notes. |
| 7B | Gerund as activity/subject, after selected verbs and prepositions, contrasting infinitives by context. 20 grammar and 16 vocabulary items; board and preference message; recognizes valid infinitive subject alternative. |
| 7C | Requirement versus choice versus prohibition; tense, questions, contextual necessity and adjective/preposition collocations. 20 grammar and 16 vocabulary items; induction notice, precise notebook context. |
| Practical English 4 | Describing fictional symptoms and asking for clarification without making health recommendations; 16 functional/grammar and 12 vocabulary items, communication note, dialogue and guided/free Writing. |
| 8A | Should for advice, expectations, negative and interrogative forms; get patterns in context. 20 grammar and 18 vocabulary items; decision board and advice with reasons. Optional response clarified. |
| 8B | First conditional as an open future possibility, clause order, negatives, contextual confusing verbs and homophones. 20 grammar and 18 vocabulary items; contingency board and explicit will target. |
| 8C | Dependent versus independent possessives, antecedents and manner adverb form/position, spelling, irregular forms. 20 grammar and 18 vocabulary items; ownership record, appearance versus manner clarified. |
| Revise and Check 7–8 | Mixed retrieval across six lessons, repair-club record, 20 grammar and 18 vocabulary items, separate fictional pharmacy exchange and connected Writing. No formal scores. |
| 9A | Second conditional as imagined alternative, first/second conditional contrast, would and if-clause forms, animal terms. 20 grammar and 18 vocabulary items; fictional exhibit plan and hypothetical Writing. |
| 9B | Present perfect duration, since starting point vs for period, ongoing state vs finished interval, feeling/duration phrases. 20 grammar and 18 vocabulary items; fictional character timeline with exact interval clarification. |
| 9C | Present perfect vs past simple time-frame selection, career/lifetime perspective, dates and follow-up questions, biography collocations. 20 grammar and 18 vocabulary items; fictional festival archive, first film directed clarified. |
| Practical English 5 | Direct and embedded questions, imperatives, movement versus position, route repair and conditional alternatives. 18 functional/grammar and 16 vocabulary items; five route checks, fictional map, dialogue and guided/free Writing. The route from station to café to information desk to cinema matches the stated orientation. Bank-to-clock alternative and cinema south entrance checked against same map. Controlled question 15 now explicitly targets the preposition at; a formal fronted variant remains accepted. |

All nine main lessons provide 20 grammar items each (180 total); the vocabulary sections provide 156 items in total. Supplements contain 100 additional grammar/functional and vocabulary items, plus contextual reading and productive practice. The keys give reasons and appropriate alternatives; these activities are self-study, not graded assessments. Six protocol files resolve the twelve exact IDs through the tutor protocol index: listening, sustained role-switched speaking, pronunciation from actual audio, variable constraints, two to four prioritized corrections and reformulation. No IPA requirement or claim about a learner's mastery. Quick Reference, Home, Curriculum, level navigation and metadata remain part of the release boundary.

## Technical evidence and correction

Completed authoring HEAD 06da3711df50b9ce59e324fb2c2f8f3c52febea2 passed [push quality](https://github.com/jccabreralosada/english-learning-course/actions/runs/52648353635), [PR quality](https://github.com/jccabreralosada/english-learning-course/actions/runs/52648358359) and [visual pilot](https://github.com/jccabreralosada/english-learning-course/actions/runs/52648358754). [Public UX](https://github.com/jccabreralosada/english-learning-course/actions/runs/52648358405) failed: 102 pages, 408 viewport/theme checks and 4,434 article links, two problems confined to the Practical English 5 street-map table in mobile light/dark. Artifact 18197044826 SHA-256 a5174e06ca18120115d0ad0bb6228b55fffe97656135671313491eb35591397e verified. Desktop light/dark screenshots reviewed; mobile captures did not pass the visibility gate.

Shortened street and landmark labels with a full prose legend, preserving all nine locations, road headings and compass orientation; explicitly located the cinema entrance. The UX capture selector now identifies the compact map; the visibility assertion is unchanged. The corrected layout has not yet passed a browser check. Require fresh exact-HEAD green Actions and inspect four new captures before promoting any records. Local MkDocs and Chromium executable were unavailable; use the existing CI strict build and browser workflow, not a reduced test. Main remains c5f25a7fa6d2d0b5e0b6e8ab32c125efa7af26fb, previous Pages run 52474323004 succeeded. No release or change to assessment/progress.

After the correction, local course validator passed (63 lesson records, 21 supplements and 102 Markdown documents); all 24 tests and Python compilation passed. Release gate correctly rejected the nine in_review lesson records and three supplements. Live Home and Unit 6 review returned HTTP 200; draft Practical English 5 returned HTTP 404. No new publication.

## Additional visual repair — 29 December 2026

Exact HEAD 9d0bcd6e0d469055f4da0b69e71ae7d49e2f74ef passed push and PR quality and visual pilot Actions, but [public UX](https://github.com/jccabreralosada/english-learning-course/actions/runs/52665005439) again failed the PE5 map's two mobile visibility checks (102 pages, 408 checks, 4,434 article links). Artifact 18204504252 SHA-256 37985eb5cdf2cfbe6909eb9bb46c21ceefef2fd6898bd6e263b322e0861ab0e6 verified. Desktop table capture confirmed continued excessive width for the 390px viewport.

Replaced the table with an original responsive SVG street network: nine landmarks, three north-south streets, three east-west roads, compass arrow, south entrance and connecting lines. All labels and route answers are unchanged in meaning; an adjacent accessible text equivalent names every landmark in row order and includes the full street-name mapping. The screenshot assertion still requires complete visibility within the viewport; it now targets the image, also requiring a loaded image and nonempty alt. Local XML/label/alt checks and a 320px raster preview passed visual inspection; this is not a real browser-mode pass. Full exact-HEAD CI and four new screenshots are required before promotion. No source scope changed; the project source fingerprints checked previously in this batch remain the documented evidence. No release status changed.

The current private scratch-copy bytes differ from historical fingerprints; direct visual recheck of the current p. 3 still confirms the PE5 function and vocabulary. See source plan for both observed hashes and scope. Historical fingerprints were retained rather than claiming binary identity. Exact HEAD archive verified against all 189 remote blob hashes; full local validator, 24 tests and Python compilation passed. The release gate correctly rejected all twelve in_review records. Local MkDocs and Chromium runtime unavailable; no browser acceptance claimed. Live Home 200, draft PE5 404.

## Release candidate — 29 December 2026

Exact corrected draft HEAD b57a2eff6071ff694c3a1e5ed2fa93fe0d246962 passed [push quality](https://github.com/jccabreralosada/english-learning-course/actions/runs/52673208911), [PR quality](https://github.com/jccabreralosada/english-learning-course/actions/runs/52673213603), [visual pilot](https://github.com/jccabreralosada/english-learning-course/actions/runs/52673213597) and [public UX](https://github.com/jccabreralosada/english-learning-course/actions/runs/52673213587), including strict MkDocs builds. Verified artifact 18209745410 SHA-256 26d3f5751f717b547914431c18002b92a5229a91a69c5a3a1c02bd7ea4df77a8: 102 pages, 408 viewport/theme checks, 4,434 rendered links/anchors, zero problems. Inspected all four corrected PE5 map screenshots: all nine labelled landmarks, connectivity, orientation and south entrance visible in desktop/mobile light/dark; the previously failing mobile gate passed without relaxing its fit requirement. All twelve learner paths included.

The current private scratch-copy fingerprints match the observations in the preceding increment, not the historical original-copy hashes; no new attribution or inferred CEFR. Existing source scope and explicit unresolved details remain unchanged. Previous Pages workflow 52474323004 and main quality 52474323151 succeeded at main c5f25a7fa6d2d0b5e0b6e8ab32c125efa7af26fb. Rehydrated and verified all 190 base blob identities before changes.

All nine lesson and three supplement statuses synchronized in syllabus and frontmatter as one release candidate. Candidate exact-head checks must succeed in ready state before protected squash. The candidate status is not a claim of live publication. No assessment or personal progress changes.

Local course validator, 24 tests, Python compilation and release gate all passed after synchronization. Local MkDocs remains unavailable; the exact corrected draft built strictly in Actions, and fresh candidate CI is mandatory. Live Home and Unit 6 review HTTP 200; draft PE5 HTTP 404. No new pages published in this increment.
