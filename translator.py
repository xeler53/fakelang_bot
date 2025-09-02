from fakelanguage import FakeLanguage

class Translator:
    def __init__(self):
        pass

    def simple_word_hash(self, word: str):
        result = 0
        for char in word:
            result = result * 31 + ord(char)
        return result

    def translate_long_word(self, word: str):
        word_max_len = len(self.language_dictionary) - 1
        words_count = len(word) // word_max_len
        remaining_part = len(word) % word_max_len
        word_parts = []
        for i in range(words_count):
            word_parts.append(word[i * word_max_len: (i + 1) * word_max_len])
        if remaining_part:
            word_parts.append(word[-remaining_part:])
            
        long_result = []
        for word_part in word_parts:
            long_result.append(self.translate_word(word_part))
        return ''.join(long_result)

    def translate_word(self, word: str):
        word_max_len = len(self.language_dictionary) - 1
        if len(word) > word_max_len:
            return self.translate_long_word(word)
        
        words_to_chose = self.language_dictionary[len(word)]
        result = words_to_chose[hash(word) % len(words_to_chose)]

        result = [ch0.upper() if ch1.isupper() else ch0.lower() for ch0,ch1 in zip(result, word)]
        
        return ''.join(result)

    def translate_text(self, text: str, language: FakeLanguage):
        self.language_dictionary = language.dictionary

        result = []

        current_word = []
        is_word = False
        for char in text:
            if char.isalpha():
                is_word = True
                current_word.append(char)
            else:
                if is_word:
                    result.append(self.translate_word(''.join(current_word)))
                    current_word = []
                is_word = False
                result.append(char)
        
        if len(current_word) != 0:
            result.append(self.translate_word(''.join(current_word)))

        return ''.join(result)