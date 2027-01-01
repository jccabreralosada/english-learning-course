"""Regression tests for the reusable curriculum quality gates."""
import importlib.util
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validate_course", ROOT / "scripts/validate_course.py")
course = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(course)
SCHEMA = json.loads((ROOT / "curriculum/lesson_metadata.schema.json").read_text(encoding="utf-8"))
VALIDATOR = Draft202012Validator(SCHEMA)


class TestCourseValidation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        syllabus = course.load_yaml(ROOT / "curriculum/master_syllabus.yaml")
        cls.record = syllabus["levels"][0]["units"][0]["lessons"][0]

    def test_current_lesson_record_is_valid(self):
        self.assertFalse(list(VALIDATOR.iter_errors(self.record)))

    def test_missing_writing_outcome_is_rejected(self):
        candidate = self.record.copy()
        candidate.pop("writing_outcome")
        self.assertTrue(list(VALIDATOR.iter_errors(candidate)))

    def test_missing_provenance_is_rejected(self):
        candidate = {**self.record, "source_references": []}
        self.assertTrue(list(VALIDATOR.iter_errors(candidate)))

    def test_unverified_lesson_cannot_claim_topics(self):
        candidate = {**self.record, "source_verification": "pending_original_index"}
        self.assertTrue(list(VALIDATOR.iter_errors(candidate)))

    def test_original_index_provenance_has_private_evidence_ref(self):
        references = self.record["source_references"]
        self.assertEqual(self.record["source_verification"], "source_index_confirmed")
        self.assertTrue(any(x.get("type") == "user_supplied_index" and
                            x.get("verified_against_user_image") and
                            course.valid_private_evidence_ref(x, self.record["id"]) for x in references))
        self.assertFalse(list(VALIDATOR.iter_errors(self.record)))

    def test_raw_private_source_fields_rejected(self):
        import copy
        record = copy.deepcopy(self.record)
        record["source_references"][0]["asset"] = "private.png"
        self.assertTrue(list(VALIDATOR.iter_errors(record)))
        course.ERRORS.clear()
        course.validate_public_evidence(record)
        self.assertTrue(any("private source fields" in e for e in course.ERRORS))
        course.ERRORS.clear()

    def test_wrong_owner_or_duplicate_evidence_rejected(self):
        import copy
        record = copy.deepcopy(self.record)
        source = record["source_references"][0]
        course.ERRORS.clear()
        record["source_references"].append(copy.deepcopy(source))
        course.validate_public_evidence(record)
        self.assertTrue(any("duplicate evidence" in e for e in course.ERRORS))
        course.ERRORS.clear()
        source["evidence_ref"] = "evidence:unrelated:1"
        course.validate_public_evidence(record)
        self.assertTrue(any("reference owner" in e for e in course.ERRORS))
        course.ERRORS.clear()

    def test_original_index_without_private_reference_is_rejected(self):
        candidate = {**self.record, "source_references": [{
            "type": "published_sample_index",
            "title": "External backup index",
            "url": "https://example.org/reference",
            "scope": "Contents 1A",
            "verified_against_user_image": False
        }]}
        self.assertTrue(list(VALIDATOR.iter_errors(candidate)))

    def test_original_index_requires_source_pronunciation(self):
        candidate = {**self.record, "source_pronunciation": [
            {"name": "word stress", "origin": "source_index_confirmed"}
        ]}
        self.assertFalse(list(VALIDATOR.iter_errors(candidate)))

    def test_blank_index_pronunciation_requires_explicit_gap(self):
        candidate = {**self.record, "source_pronunciation": []}
        self.assertTrue(list(VALIDATOR.iter_errors(candidate)))
        candidate["source_topic_gaps"] = ["pronunciation"]
        self.assertFalse(list(VALIDATOR.iter_errors(candidate)))
        candidate.pop("source_pronunciation")
        self.assertTrue(list(VALIDATOR.iter_errors(candidate)))

    def test_verified_gap_cannot_claim_source_topic(self):
        candidate = {**self.record, "source_topic_gaps": ["pronunciation"]}
        self.assertTrue(list(VALIDATOR.iter_errors(candidate)))
        candidate = {**self.record, "source_topic_gaps": ["vocabulary"]}
        self.assertTrue(list(VALIDATOR.iter_errors(candidate)))
        candidate["vocabulary"] = [{"name": "independent interview phrases", "origin": "program_extension"}]
        self.assertFalse(list(VALIDATOR.iter_errors(candidate)))
        candidate.pop("source_topic_gaps")
        self.assertTrue(list(VALIDATOR.iter_errors(candidate)))

    def test_invalid_editorial_status_is_rejected(self):
        candidate = {**self.record, "editorial_status": "mastered"}
        self.assertTrue(list(VALIDATOR.iter_errors(candidate)))

    def test_published_1a_and_1b_metadata_match_curriculum(self):
        syllabus = course.load_yaml(ROOT / "curriculum/master_syllabus.yaml")
        records = {x["id"]: x for x in syllabus["levels"][0]["units"][0]["lessons"]}
        for code in "ab":
            page = ROOT / f"docs/elementary/unit_01/lesson_{code}.md"
            front, body = course.frontmatter_and_body(page.read_text(encoding="utf-8"))
            self.assertEqual(front["editorial_status"], "published")
            self.assertEqual(front["editorial_status"], records[front["lesson_id"]]["editorial_status"])
            self.assertFalse(any(regex.search(body) for regex, _ in course.EDITORIAL_LEAKS))
        c = records["elementary.unit_01.lesson_c"]
        self.assertIn(c["editorial_status"], {"planning_pending_source", "in_review", "published"})
        page_c = ROOT / "docs/elementary/unit_01/lesson_c.md"
        if page_c.exists():
            front, _ = course.frontmatter_and_body(page_c.read_text(encoding="utf-8"))
            self.assertEqual(c["editorial_status"], front["editorial_status"])

    def test_release_gate_rejects_review_status_before_merge(self):
        syllabus = course.load_yaml(ROOT / "curriculum/master_syllabus.yaml")
        config = course.load_yaml(ROOT / "mkdocs.yml")
        lesson = syllabus["levels"][0]["units"][0]["lessons"][0]
        saved = lesson["editorial_status"]
        old_errors = list(course.ERRORS)
        try:
            lesson["editorial_status"] = "in_review"
            course.ERRORS.clear()
            course.check_publication_consistency(syllabus, config, require_published=True)
            self.assertTrue(any("requires published status" in msg for msg in course.ERRORS))
        finally:
            lesson["editorial_status"] = saved
            course.ERRORS[:] = old_errors

    def test_release_gate_matches_status_of_current_navigated_lessons(self):
        syllabus = course.load_yaml(ROOT / "curriculum/master_syllabus.yaml")
        config = course.load_yaml(ROOT / "mkdocs.yml")
        old_errors = list(course.ERRORS)
        try:
            course.ERRORS.clear()
            course.check_publication_consistency(syllabus, config, require_published=True)
            # Derive the expected release failures from every actual lesson,
            # including future levels and units. Draft branches may contain
            # in-review pages; the real release gate must reject each one.
            records = {
                record["id"]: record
                for level in syllabus["levels"]
                for unit in level.get("units", [])
                for record in unit.get("lessons", [])
            }
            expected = []
            for page in sorted((ROOT / "docs").rglob("lesson_*.md")):
                metadata, _ = course.frontmatter_and_body(page.read_text(encoding="utf-8"))
                lesson_id = metadata["lesson_id"]
                self.assertIn(lesson_id, records)
                status = records[lesson_id]["editorial_status"]
                if status != "published":
                    relative = page.relative_to(ROOT / "docs").as_posix()
                    expected.append(f"{relative}: release page requires published status, found {status}")
            self.assertCountEqual(course.ERRORS, expected)

            # A draft validation must still pass all consistency checks,
            # including frontmatter, navigation and public copy.
            course.ERRORS.clear()
            course.check_publication_consistency(syllabus, config, require_published=False)
            self.assertEqual(course.ERRORS, [])
        finally:
            course.ERRORS[:] = old_errors

    def test_editorial_leak_patterns_are_precise(self):
        disallowed = [
            "Editorial draft — not approved", "Available on development branch",
            "This lesson is not yet published", "See Pull Request #17",
            "source copy: elementary_99.png", "Lesson ID: elementary.unit_01.lesson_a"
        ]
        allowed = [
            "Review the grammar and practise the questions.",
            "This is an ungraded assessment practice activity.",
            "Check the review section after completing the exercises.",
            "You can repeat the pronunciation exercise.",
            "An original learning program based on published research."
        ]
        for value in disallowed:
            self.assertTrue(any(regex.search(value) for regex, _ in course.EDITORIAL_LEAKS), value)
        for value in allowed:
            self.assertFalse(any(regex.search(value) for regex, _ in course.EDITORIAL_LEAKS), value)

    def test_frontmatter_is_separate_from_student_copy(self):
        text = "\n".join(["---", "editorial_status: published", "lesson_id: test.id", "---",
                           "# Lesson", "Review the examples."])
        front, body = course.frontmatter_and_body(text)
        self.assertEqual(front["editorial_status"], "published")
        self.assertNotIn("editorial_status", body)
        self.assertIn("Review the examples.", body)

    def test_unit_01_tutor_protocol_resolves_by_exact_lesson_id(self):
        """Each published Unit 1 lesson has precisely one isolated tutor section."""
        import re
        syllabus = course.load_yaml(ROOT / "curriculum/master_syllabus.yaml")
        lessons = syllabus["levels"][0]["units"][0]["lessons"]
        protocol = (ROOT / "governance/unit_01_tutor_protocol.md").read_text(encoding="utf-8")
        headings = re.findall(r"^## (elementary\.unit_01\.lesson_[a-c])$", protocol, re.M)
        expected = [lesson["id"] for lesson in lessons if lesson["editorial_status"] == "published"]
        self.assertEqual(headings, expected)
        for index, lesson_id in enumerate(headings):
            heading = "## " + lesson_id
            start = protocol.index(heading + "\n", protocol.index("## Lookup by lesson ID"))
            start += len(heading) + 1
            end = protocol.find("\n## elementary.unit_01.lesson_", start)
            section = protocol[start:end if end >= 0 else None]
            for skill in ("### Listening", "### Speaking", "### Pronunciation"):
                self.assertIn(skill, section, f"{lesson_id} missing {skill}")
            self.assertGreater(len(section.strip()), 350)

    def test_all_visible_main_lessons_resolve_to_exact_tutor_sections(self):
        """Every materialized A/B/C page has a uniquely retrievable oral protocol."""
        import re
        for page in sorted((ROOT / "docs").rglob("lesson_*.md")):
            front, _ = course.frontmatter_and_body(page.read_text(encoding="utf-8"))
            lesson_id = front["lesson_id"]
            level, unit, _ = lesson_id.split(".")
            name = "unit_01_tutor_protocol.md" if (level, unit) == ("elementary", "unit_01") else f"{level}_{unit}_tutor_protocol.md"
            path = ROOT / "governance" / name
            with self.subTest(lesson_id=lesson_id):
                self.assertTrue(path.is_file(), f"Missing protocol: {path.name}")
                protocol = path.read_text(encoding="utf-8")
                marker = r"^## " + re.escape(lesson_id) + r"$"
                matches = list(re.finditer(marker, protocol, re.M))
                self.assertEqual(len(matches), 1, f"Expected one exact heading for {lesson_id}")
                section = re.split(r"^## ", protocol[matches[0].end():], maxsplit=1, flags=re.M)[0]
                for skill in ("Listening", "Speaking", "Pronunciation"):
                    self.assertRegex(section, r"(?m)^### " + skill + r"\b")
                self.assertGreater(len(section.strip()), 350)

    def test_elementary_first_six_units_sustained_oral_guidance(self):
        """Check explicit formative conversation safeguards in both authored batches."""
        import re
        syllabus = course.load_yaml(ROOT / "curriculum/master_syllabus.yaml")
        units = syllabus["levels"][0]["units"][:6]
        self.assertEqual([unit["number"] for unit in units], [1, 2, 3, 4, 5, 6])
        count = 0
        for unit in units:
            number = unit["number"]
            name = ("unit_01_tutor_protocol.md" if number == 1
                    else f"elementary_unit_{number:02}_tutor_protocol.md")
            activities = [(lesson["id"], ROOT / "governance" / name)
                          for lesson in unit["lessons"]]
            followup = unit["source_followup"]
            activities.append((followup["activity_id"], ROOT / followup["tutor_protocol"]))
            self.assertEqual(len(activities), 4)
            for identifier, path in activities:
                with self.subTest(identifier=identifier):
                    source = path.read_text(encoding="utf-8")
                    marker = "## " + identifier + "\n"
                    self.assertEqual(source.count(marker), 1)
                    section = source.split(marker, 1)[1].split("\n## ", 1)[0]
                    self.assertRegex(section, r"(?i)five minutes")
                    self.assertRegex(section, r"(?i)two to four")
                    self.assertRegex(section, r"(?i)reformulat")
                    self.assertRegex(section, r"(?i)stop")
                    self.assertRegex(section, r"(?i)(?:not|never|neither|without).*?(?:mandatory|minimum|criterion|grading|scor)")
                    count += 1
        self.assertEqual(count, 24)

    def test_elementary_later_authored_sustained_oral_guidance(self):
        """Check the same formative safeguards as Units 1–6 as later pages appear."""
        syllabus = course.load_yaml(ROOT / "curriculum/master_syllabus.yaml")
        for unit in syllabus["levels"][0]["units"][6:]:
            protocol = ROOT / "governance" / f"elementary_unit_{unit['number']:02}_tutor_protocol.md"
            activities = [(lesson["id"], protocol) for lesson in unit.get("lessons", [])
                          if lesson.get("editorial_status") in {"in_review", "approved", "published"}]
            followup = unit.get("source_followup", {})
            if followup.get("path") and followup.get("tutor_protocol"):
                activities.append((followup["activity_id"], ROOT / followup["tutor_protocol"]))
            for identifier, path in activities:
                with self.subTest(identifier=identifier):
                    source = path.read_text(encoding="utf-8")
                    marker = "## " + identifier + "\n"
                    self.assertEqual(source.count(marker), 1)
                    section = source.split(marker, 1)[1].split("\n## ", 1)[0]
                    for pattern in (r"(?i)five minutes", r"(?i)two to four",
                                    r"(?i)reformulat", r"(?i)stop",
                                    r"(?i)(?:not|never|neither|without).*?(?:mandatory|minimum|criterion|grading|scor)"):
                        self.assertRegex(section, pattern)

    def test_supplementary_activity_metadata_and_protocol(self):
        syllabus = course.load_yaml(ROOT / "curriculum/master_syllabus.yaml")
        config = course.load_yaml(ROOT / "mkdocs.yml")
        old_errors = list(course.ERRORS)
        try:
            course.ERRORS.clear()
            course.check_supplementary_activities(syllabus, config)
            self.assertEqual(course.ERRORS, [])
            record = syllabus["levels"][0]["units"][0]["source_followup"]
            record["editorial_status"] = "in_review"
            course.ERRORS.clear()
            course.check_supplementary_activities(syllabus, config, require_published=True)
            self.assertTrue(any("release requires published supplementary status" in e for e in course.ERRORS))
        finally:
            course.ERRORS[:] = old_errors

    def test_release_gate_matches_every_registered_supplementary_activity(self):
        syllabus = course.load_yaml(ROOT / "curriculum/master_syllabus.yaml")
        config = course.load_yaml(ROOT / "mkdocs.yml")
        records = []
        for level in syllabus["levels"]:
            records.extend(unit["source_followup"] for unit in level.get("units", [])
                           if unit.get("source_followup", {}).get("activity_id"))
            records.extend(record for record in level.get("source_sections", [])
                           if record.get("activity_id"))
        expected = sorted(
            f"{record['activity_id']}: release requires published supplementary status"
            for record in records if record["editorial_status"] != "published"
        )
        old_errors = list(course.ERRORS)
        try:
            course.ERRORS.clear()
            course.check_supplementary_activities(syllabus, config, require_published=True)
            self.assertEqual(sorted(course.ERRORS), expected)
        finally:
            course.ERRORS[:] = old_errors

    def test_supplementary_provenance_and_prerequisites_are_enforced(self):
        syllabus = course.load_yaml(ROOT / "curriculum/master_syllabus.yaml")
        config = course.load_yaml(ROOT / "mkdocs.yml")
        record = syllabus["levels"][0]["units"][0]["source_followup"]
        record["source_references"][0]["evidence_ref"] = "invalid"
        record["practice_scope_origin"] = "source_index_confirmed"
        record["prerequisites"] = ["elementary.unit_99.lesson_a"]
        old_errors = list(course.ERRORS)
        try:
            course.ERRORS.clear()
            course.check_supplementary_activities(syllabus, config)
            self.assertTrue(any("original-index evidence reference and scope" in e for e in course.ERRORS))
            self.assertTrue(any("distinguished from index topics" in e for e in course.ERRORS))
            self.assertTrue(any("mismatched supplementary prerequisites" in e for e in course.ERRORS))
        finally:
            course.ERRORS[:] = old_errors

    def test_external_supplementary_source_cannot_claim_private_verification(self):
        syllabus = course.load_yaml(ROOT / "curriculum/master_syllabus.yaml")
        config = course.load_yaml(ROOT / "mkdocs.yml")
        level = next(x for x in syllabus["levels"] if x["id"] == "pre_intermediate")
        record = next(x for x in level["source_sections"] if x.get("activity_id") == "pre_intermediate.unit_10.revise_and_check")
        old_errors = list(course.ERRORS)
        try:
            record["source_references"][0]["verified_against_user_image"] = True
            record["grammar"] = "unsupported topic"
            record["practice_scope_origin"] = "source_index_confirmed"
            course.ERRORS.clear()
            course.check_supplementary_activities(syllabus, config)
            self.assertTrue(any("authoritative URL, scope" in e for e in course.ERRORS))
            self.assertTrue(any("unsupported supplementary source topic" in e for e in course.ERRORS))
            self.assertTrue(any("distinguished from index topics" in e for e in course.ERRORS))
        finally:
            course.ERRORS[:] = old_errors

    def test_external_link_is_not_local(self):
        self.assertIsNone(course.local_target(ROOT / "docs/index.md", "https://example.org/external"))

    def test_local_link_resolves(self):
        target = course.local_target(ROOT / "docs/index.md", "elementary/index.md")
        self.assertTrue(target.is_file())


if __name__ == "__main__":
    unittest.main()

