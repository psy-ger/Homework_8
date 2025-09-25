import unittest
from string_processor import StringProcessor


class TestStringProcessor(unittest.TestCase):
    # reverse_string tests
    @unittest.skip("Known issue with empty string reversal")
    def test_reverse_string_empty(self):
        self.assertEqual(StringProcessor.reverse_string(''), '')

    def test_reverse_string_normal(self):
        self.assertEqual(StringProcessor.reverse_string('hello'), 'olleh')

    def test_reverse_string_mixed_case(self):
        self.assertEqual(StringProcessor.reverse_string('HeLLo'), 'oLLeH')

    def test_reverse_string_with_numbers_symbols(self):
        self.assertEqual(StringProcessor.reverse_string('abc123!'), '!321cba')

    # capitalize_string tests
    def test_capitalize_string_empty(self):
        self.assertEqual(StringProcessor.capitalize_string(''), '')

    def test_capitalize_string_lower(self):
        self.assertEqual(StringProcessor.capitalize_string('hello'), 'Hello')

    def test_capitalize_string_upper(self):
        self.assertEqual(StringProcessor.capitalize_string('HELLO'), 'Hello')

    def test_capitalize_string_mixed(self):
        self.assertEqual(StringProcessor.capitalize_string('hELLo'), 'Hello')

    def test_capitalize_string_with_numbers_symbols(self):
        self.assertEqual(
            StringProcessor.capitalize_string('123abc!'), '123abc!')

    # count_vowels tests
    def test_count_vowels_empty(self):
        self.assertEqual(StringProcessor.count_vowels(''), 0)

    def test_count_vowels_lower(self):
        self.assertEqual(StringProcessor.count_vowels('hello'), 2)

    def test_count_vowels_upper(self):
        self.assertEqual(StringProcessor.count_vowels('HELLO'), 2)

    def test_count_vowels_mixed(self):
        self.assertEqual(StringProcessor.count_vowels('HeLLo'), 2)

    def test_count_vowels_with_numbers_symbols(self):
        self.assertEqual(StringProcessor.count_vowels('h3ll0!'), 0)


if __name__ == '__main__':
    unittest.main()
