class Solution(object):
    def isAcronym(self, words, s):
        m=""
        for i in words:
            m+=i[0]
        if m==s:
            return True
        else:
            return False

        