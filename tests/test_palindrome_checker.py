import unittest
from palindrome_checker import is_palindrome


class TestPalindromeChecker(unittest.TestCase):

    def test_basic_palindromes(self):
        """Test simple words that are palindromes."""
        # Odd length
        self.assertTrue(is_palindrome("radar"))
        self.assertTrue(is_palindrome("level"))
        # Even length
        self.assertTrue(is_palindrome("noon"))
        self.assertTrue(is_palindrome("abba"))

    def test_basic_non_palindromes(self):
        """Test simple words that are NOT palindromes."""
        self.assertFalse(is_palindrome("python"))
        self.assertFalse(is_palindrome("hello"))
        self.assertFalse(is_palindrome("ab"))

    def test_case_sensitivity(self):
        """Test mixed case input."""
        # Should be converted to lowercase and return True
        self.assertTrue(is_palindrome("Madam"))
        self.assertTrue(is_palindrome("RaceCar"))

    def test_phrase_with_spaces_and_punctuation(self):
        """Test phrases with spaces and punctuation marks."""
        # "amanaplanacanalpanama" -> True
        self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))
        # "nolemonnomelon" -> True
        self.assertTrue(is_palindrome("No 'lemon', no melon!"))

    def test_numeric_palindromes(self):
        """Test strings containing numbers."""
        self.assertTrue(is_palindrome("12321"))
        self.assertTrue(is_palindrome("12 3 21"))  # Spaces ignored
        self.assertFalse(is_palindrome("12345"))

    def test_edge_cases_empty_and_single(self):
        """Test empty strings and single characters."""
        # Empty string -> empty deque -> loop doesn't run -> Returns True
        self.assertTrue(is_palindrome(""))
        # Single char -> deque size 1 -> loop doesn't run -> Returns True
        self.assertTrue(is_palindrome("a"))
        self.assertTrue(is_palindrome("Z"))

    def test_only_special_characters(self):
        """Test strings with no alphanumeric characters."""
        # Filter removes all chars -> empty deque -> Returns True
        self.assertTrue(is_palindrome("..."))
        self.assertTrue(is_palindrome("!@#$%^"))

    def test_almost_palindrome(self):
        """Test strings that match until the very end or middle."""
        # Fails at the first comparison
        self.assertFalse(is_palindrome("abbc"))
        # Fails in the middle
        self.assertFalse(is_palindrome("abaca"))


if __name__ == '__main__':
    unittest.main()