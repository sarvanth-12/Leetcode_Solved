class Solution(object):
    def reversePrefix(self, s, k):
        m=s[:k][::-1]+s[k:]
        return m
        