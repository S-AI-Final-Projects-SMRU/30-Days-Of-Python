"""Tests for the R27-T002 typed profile normalizer (boundary + invalid input)."""

import unittest

from example import normalize_profile

FIXTURE = {"name": " Ada ", "age": "20", "active": "false"}
EXPECTED = {"name": "Ada", "age": 20, "active": False}


def profile(**overrides):
    record = {"name": "Ada", "age": "20", "active": "true"}
    record.update(overrides)
    return record


class TestContract(unittest.TestCase):
    def test_fixture_yields_expected_record(self):
        self.assertEqual(normalize_profile(FIXTURE), EXPECTED)

    def test_age_twenty_is_rejected(self):
        with self.assertRaises(ValueError):
            normalize_profile(profile(age="twenty"))

    def test_input_record_is_not_modified(self):
        record = dict(FIXTURE)
        normalize_profile(record)
        self.assertEqual(record, FIXTURE)


class TestActiveBoundary(unittest.TestCase):
    def test_string_false_is_not_true(self):
        # The boundary: bool("false") is True, the normalizer must return False.
        self.assertTrue(bool("false"))
        result = normalize_profile(profile(active="false"))
        self.assertIs(result["active"], False)

    def test_case_and_spaces_are_ignored(self):
        self.assertIs(normalize_profile(profile(active=" FALSE "))["active"], False)
        self.assertIs(normalize_profile(profile(active="True"))["active"], True)

    def test_real_bools_pass_through(self):
        self.assertIs(normalize_profile(profile(active=False))["active"], False)
        self.assertIs(normalize_profile(profile(active=True))["active"], True)

    def test_other_text_and_empty_are_rejected(self):
        for bad in ("yes", "0", "", "   "):
            with self.subTest(active=bad), self.assertRaises(ValueError):
                normalize_profile(profile(active=bad))


class TestAgeAndNameBoundaries(unittest.TestCase):
    def test_age_edges(self):
        self.assertEqual(normalize_profile(profile(age="0"))["age"], 0)
        self.assertEqual(normalize_profile(profile(age=" 20 "))["age"], 20)
        self.assertEqual(normalize_profile(profile(age=20))["age"], 20)

    def test_invalid_ages_are_rejected(self):
        for bad in ("", "  ", "-1", "20.5", -1):
            with self.subTest(age=bad), self.assertRaises(ValueError):
                normalize_profile(profile(age=bad))
        with self.assertRaises(TypeError):
            normalize_profile(profile(age=True))

    def test_blank_name_and_missing_field_are_rejected(self):
        for bad in ("", "   "):
            with self.subTest(name=bad), self.assertRaises(ValueError):
                normalize_profile(profile(name=bad))
        with self.assertRaises(ValueError):
            normalize_profile({"name": "Ada", "age": "20"})


if __name__ == "__main__":
    unittest.main()
