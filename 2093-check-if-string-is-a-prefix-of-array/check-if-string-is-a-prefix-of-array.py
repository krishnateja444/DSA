class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        res = ""
        for ch in words :
            res += ch
            if res == s :
                return True
        return False

        