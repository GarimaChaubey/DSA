from collections import Counter

class Solution(object):
    def minDeletion(self, s, k):
        freq = Counter(s)

        if len(freq) <= k:
            return 0

        values = sorted(freq.values())

        remove = len(freq) - k

        return sum(values[:remove])
