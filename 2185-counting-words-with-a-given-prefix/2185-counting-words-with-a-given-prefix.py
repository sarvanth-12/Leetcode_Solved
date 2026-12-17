class Solution(object):
    def prefixCount(self, words, pref):
        c=0
        for i in range(len(words)):
            m=words[i][:len(pref)]
            if pref ==m:
                c+=1
        return c