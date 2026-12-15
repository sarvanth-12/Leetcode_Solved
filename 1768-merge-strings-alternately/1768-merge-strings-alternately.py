class Solution(object):
    def mergeAlternately(self, word1, word2):
        q=""
        for i in range(max(len(word1),len(word2))):
            if i<len(word1):
                q+=word1[i]
            if i<len(word2):
                q+=word2[i]
        return q
