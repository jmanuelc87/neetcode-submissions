class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
        s1 = s1.split()
        s2 = s2.split()
        ref = {}

        for w in s1:
            ref[w] = 1 + ref.get(w, 0)
        for w in s2:
            ref[w] = 1 + ref.get(w, 0)

        values = []

        for i, v in ref.items():
            if v == 1:
                values.append(i)

        return values