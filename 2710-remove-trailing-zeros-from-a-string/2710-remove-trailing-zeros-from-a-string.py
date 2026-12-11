class Solution(object):
    def removeTrailingZeros(self, num):
        k=str(num)[::-1]
        m=int(k)
        return str(m)[::-1]
            