class Solution(object):
    def truncateSentence(self, s, k):
        m=s.split(" ")
        l=m[:k]
        p=" ".join(l)
        return p
        