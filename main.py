class Solution:
    def romanToInt(self, s: str) -> int:
        dic = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
        sol = 0
        for idx, l in enumerate(s):
            if len(s) == idx + 1 or dic[s[idx]] >= dic[s[idx + 1]]:
                sol += dic[s[idx]]
            else:
                sol -= dic[s[idx]]
        return sol


S = Solution()
print(S.romanToInt("LVIII"))
