class Solution(object):
    def arrayStringsAreEqual(self, word1, word2):
        m="".join(word1)
        m1="".join(word2)
        if m==m1:
            return True
        else:
            return False