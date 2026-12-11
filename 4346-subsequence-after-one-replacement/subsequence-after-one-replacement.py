class Solution(object):
    def canMakeSubsequence(self, s, t):
        n = len(s)

        if n > len(t):
            return False

        i = 0
        j = 0

        for ch in t:

            if j < n and s[j] == ch:
                j += 1

            j = max(j, i + 1)

            if i < n and s[i] == ch:
                i += 1

            if j == n:
                return True

        return False
