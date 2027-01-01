# Autonomous editorial release workflow

Effective 23 December 2026: Juan expressly authorized autonomous development, review, Squash merge and publication of this public course without per-PR approval, provided academic and technical gates are met. This is a standing authorization for course content, not for the private learner-progress repository or changes to assessment rules. This decision supersedes the prior per-PR approval requirement for this course. Do not bypass repository protections.

## Work batches

- First deployment batch: Elementary Units 1–3. Unit 1 A/B/C already exist; complete Practical English 1, then Unit 2 A/B/C and Revise and Check 1–2, then Unit 3 A/B/C and Practical English 2.
- Continue in three consecutive units of each level, with the final remainder if a level has fewer than three. Preserve curriculum structure (seven levels, 72 units, 168 main lessons; supplementary sections separate).
- Use a feature branch and draft PR per batch; resume the current open batch on later runs. Keep incomplete content in the draft branch. No next batch until the previous deployment is verified.
- Check current Git state and Actions at start; avoid concurrent branches or duplicate content. No changes to private data or scoring.

## Academic gate

Verify original index/source availability and exact topic mapping. Develop one lesson at a time using the lesson template and pedagogical guidelines, including bilingual core concepts, deep original explanations, natural contexts, progressive ungraded exercises with reasons, Writing, accessible useful visuals, and three oral skill outcomes and a tutor protocol. Do not reproduce textbook text, images or exercises, or invent source evidence. Link references/prerequisites, add cumulative review and separate Practical/Colloquial English and Revise and Check as appropriate. Update curriculum metadata and Quick Reference incrementally.

## Technical and release gate

Update navigation, learner-facing availability and links. Validate local Markdown and curriculum/schema, alt text, strict MkDocs, tests and desktop/mobile light/dark browser QA with new pages included. Review content semantically and check answers. A batch is ready only when all planned pages and companion sections are complete; synchronize published metadata and mark the PR ready. Confirm all applicable GitHub checks on the exact current head are successful; squash merge with expected head SHA. Confirm GitHub Pages deployment on the merge revision and learner-facing page HTTP success and correct content. If pending or failed, preserve the actual state, fix problems and continue on the next execution. No claims of success from a commit alone.

The scheduled task resumes development and reports real progress. Scope limits apply even if a task is interrupted. At the end of all seven levels, complete an academic and technical audit, report the result and stop recurring development.

### Private evidence gate

Before marking source topics confirmed, retrieve the private English course evidence register in the project Library and check the actual source copy and topic scope. Record the filename, digest and scope privately against its stable public evidence_ref. Never include private filenames, digests or source scans in public commits, PRs or CI. If unavailable or changed, record the gap privately; do not claim direct confirmation without evidence. CI validates public ID structure, not private bytes. The existing academic and release gates remain mandatory.
