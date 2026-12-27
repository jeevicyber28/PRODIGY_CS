import unittest
from password_checker import check_password_strength


class TestPasswordChecker(unittest.TestCase):
    def test_strong_password_passes_all_checks(self):
        rating, feedback = check_password_strength("Str0ng!Pass#26")
        self.assertEqual(rating, "Strong password!")
        self.assertEqual(feedback, [])

    def test_moderate_password_returns_missing_criteria(self):
        rating, feedback = check_password_strength("Abcdef12")
        self.assertEqual(rating, "Moderate password.")
        self.assertTrue(any("special character" in item for item in feedback))

    def test_weak_short_password(self):
        rating, feedback = check_password_strength("abc")
        self.assertEqual(rating, "Weak password.")
        self.assertGreaterEqual(len(feedback), 3)

    def test_whitespace_not_treated_as_special_and_type_check(self):
        rating, feedback = check_password_strength("Abcd1234 ")
        self.assertEqual(rating, "Moderate password.")
        self.assertTrue(any("special character" in item for item in feedback))

        blank_rating, blank_feedback = check_password_strength("        ")
        self.assertEqual(blank_rating, "Weak password.")
        self.assertTrue(any("empty" in item for item in blank_feedback))

        with self.assertRaises(TypeError):
            check_password_strength(None)

    def test_common_weak_password_rejected(self):
        rating, feedback = check_password_strength("P@ssw0rd")
        self.assertEqual(rating, "Weak password.")
        self.assertTrue(any("commonly leaked" in item for item in feedback))

    def test_ascii_digits_and_repeated_run_penalty(self):
        rating_rep, fb_rep = check_password_strength("AAAA1111a!")
        self.assertEqual(rating_rep, "Moderate password.")
        self.assertTrue(any("repeating" in item for item in fb_rep))

        rating_uni, fb_uni = check_password_strength("Abcd!٢٣٤")
        self.assertTrue(any("number" in item for item in fb_uni))


if __name__ == "__main__":
    unittest.main()
