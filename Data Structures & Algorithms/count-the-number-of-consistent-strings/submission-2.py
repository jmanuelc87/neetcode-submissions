class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        s1 = set(allowed)

        res = 0
        for word in words:
            if s1.issuperset(set(word)):
                res += 1

        return res