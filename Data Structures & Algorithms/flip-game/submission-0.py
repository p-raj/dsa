class Solution:
    def generatePossibleNextMoves(self, currentState: str) -> List[str]:
        lft = 0
        S = currentState
        ans = []
        while lft < len(S) - 1:
            rgt = lft + 1
            if S[lft] == S[rgt] == '+':
                ans.append(
                    S[:lft] + '--' + S[rgt+1:]

                )
            lft += 1
        return ans
