class Solution(object):
    def isPrefixString(self, s, words):
        r=""
        for i in words:
            r+=i
            if r==s:
                return True
            if len(r)>len(s):
                return False
        return False