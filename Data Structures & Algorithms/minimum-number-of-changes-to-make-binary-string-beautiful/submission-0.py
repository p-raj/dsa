class Solution:
    def minChanges(self, s: str) -> int:
        # 00 ->
        # 01 -> 00 / 11
        # 10 -> 11 / 00
        unpaired = {
            "0": 0,
            "1": 0,
        }
        for idx in list(range(0, len(s), 2)):
            if s[idx] == s[idx+1]:
                continue
            unpaired[s[idx]] += 1
            unpaired[s[idx+1]] += 1
        return unpaired["0"] if unpaired["0"] < unpaired["1"] else unpaired["1"]