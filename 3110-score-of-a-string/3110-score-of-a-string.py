class Solution(object):
    def scoreOfString(self, s):
        k=0
        for i in range(0,len(s)-1):
            k+=abs(ord(s[i])-ord(s[i+1]))
        return k
        