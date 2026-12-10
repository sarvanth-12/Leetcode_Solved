class Solution(object):
    def isPowerOfThree(self, n):
        for i in range(0,31):
            if 3**i==n:
                return True
        return False
        