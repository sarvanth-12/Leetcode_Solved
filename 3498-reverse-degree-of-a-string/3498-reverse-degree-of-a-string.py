class Solution(object):
    def reverseDegree(self, s):
        k=0
        l=1
        for i in range(len(s)):
            k+=l*(123-ord(s[i]))
            l+=1
        return k

        