class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        cnt = Counter(words[0])

        for w in words:
            curr = Counter(w)
            for c in cnt:
                cnt[c] = min(cnt[c], curr[c])

        res = []
        for c in cnt:
            for _ in range(cnt[c]):
                res.append(c)
        
        return res