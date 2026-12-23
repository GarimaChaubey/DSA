class Solution(object):
    def appealSum(self, s):
        ans = 0
        n = len(s)

        for ch in set(s):
            last = -1

            for i in range(n):
                if s[i] == ch:
                    last = i

                ans += last + 1

        return ans
