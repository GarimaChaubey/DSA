class Solution(object):
    def flipLights(self, n, presses):
        n = min(n, 6)
        states = set()

        for mask in range(16):
            count = bin(mask).count('1')

            if count > presses:
                continue

            if (presses - count) % 2 != 0:
                continue

            bulbs = [1] * n

            for j in range(1, n + 1):

                if mask & 1:
                    bulbs[j - 1] ^= 1

                if mask & 2 and j % 2 == 0:
                    bulbs[j - 1] ^= 1

                if mask & 4 and j % 2 == 1:
                    bulbs[j - 1] ^= 1

                if mask & 8 and j % 3 == 1:
                    bulbs[j - 1] ^= 1

            states.add(tuple(bulbs))

        return len(states)
