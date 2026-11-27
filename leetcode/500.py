# Keyboard Row
class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        row1 = set("qwertyuiop")
        row2 = set("asdfghjkl")
        row3 = set("zxcvbnm")
        # words = [words.lower() for i in words]

        result = []
        for word in words:
            letters = set(word.lower())
            if letters <= row1 or letters <= row2 or letters <= row3:
                result.append(word)
        return result
