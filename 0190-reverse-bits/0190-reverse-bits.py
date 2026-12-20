class Solution(object):
    def reverseBits(self, n):
        m=bin(n)[2:].zfill(32)
        return int(m[::-1],2)
        