class Solution(object):
    def checkIfPangram(self, sentence):
        k="qwertyuiopasdfghjklzxcvbnm"
        l=""
        for i in sentence:
            if i not in l:
                l+=i
        return len(l)==len(k)