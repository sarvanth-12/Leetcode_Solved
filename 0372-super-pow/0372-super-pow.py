class Solution(object):
    def superPow(self, a, b):
        l="".join(map(str,b))
        return pow(a,int(l),1337)
        