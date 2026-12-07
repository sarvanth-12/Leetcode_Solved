class Solution(object):
    def reversePrefix(self, word, ch):
        if ch not in word:
            return word
        l=word.find(ch)
        k=word[l::-1]+word[l+1:]
        return k