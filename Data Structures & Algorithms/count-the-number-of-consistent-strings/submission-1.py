class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        cnt = [0 for _ in range(26)]

        for a in allowed:
            cnt[ord(a) - ord("z") - 1] += 1

        res = 0
        for word in words:
            wcnt = [0 for _ in range(26)]

            for w in word:
                wcnt[ord(w) - ord("z") - 1] += 1

            if set(i for i in range(26) if cnt[i]).issuperset(set(i for i in range(26) if wcnt[i])):
                res += 1

        return res
