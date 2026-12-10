class Solution(object):
    def isPowerOfTwo(self, n):
        for i in range(0,31):
            if 2**i==n:
                return True
        return False

        