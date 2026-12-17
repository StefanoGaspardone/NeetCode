class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        chars = {}

        for ch in s:
            chars[ch] = chars.get(ch, 0) + 1

        for ch in t:
            chars[ch] = chars.get(ch, 0) - 1

        for val in chars.values():
            if val != 0:
                return False

        return True