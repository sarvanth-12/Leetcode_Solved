class Solution(object):
    def nextGreatestLetter(self, n, t):
        for i in range(len(n)):
            if ord(n[i])-ord(t)>0:
                return n[i]
        return n[0]

        