
class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        n = len(s)
        m = len(sub)

        allowed = set()

        for old, new in mappings:
            allowed.add((old, new))

        for i in range(n - m + 1):

            for j in range(m):

                if sub[j] == s[i + j]:
                    continue

                if (sub[j], s[i + j]) not in allowed:
                    break

            else:
                return True

        return False
