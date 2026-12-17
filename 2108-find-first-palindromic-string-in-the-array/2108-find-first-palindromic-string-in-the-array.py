class Solution(object):
    def firstPalindrome(self, words):
        for i in range(len(words)):
            m=words[i][::-1]
            if m==words[i]:
                return m
        return ""
        