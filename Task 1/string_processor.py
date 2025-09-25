class StringProcessor:
    @staticmethod
    def reverse_string(s: str) -> str:
        return s[::-1]

    @staticmethod
    def capitalize_string(s: str) -> str:
        return s.capitalize()

    @staticmethod
    def count_vowels(s: str) -> int:
        vowels = 'aeiouAEIOU'
        return sum(1 for char in s if char in vowels)
