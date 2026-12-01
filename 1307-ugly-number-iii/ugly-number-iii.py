
class Solution(object):
    def nthUglyNumber(self, n, a, b, c):

        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a

        def lcm(a, b):
            return (a * b) // gcd(a, b)

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        left = 1
        right = 2 * 10**9

        while left < right:
            mid = (left + right) // 2

            count = (mid // a + mid // b + mid // c
                     - mid // ab - mid // bc - mid // ac
                     + mid // abc)

            if count < n:
                left = mid + 1
            else:
                right = mid

        return left
