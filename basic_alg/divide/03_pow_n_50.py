class Solution:
    def myPow(self, x: float, n: int) -> float:
        def helper(no):
            if no == 0:
                return 1
            y = helper(no // 2)
            return y * y if no % 2 == 0 else y * y * x

        return helper(n)


so = Solution()
print(so.myPow(3, 3))
