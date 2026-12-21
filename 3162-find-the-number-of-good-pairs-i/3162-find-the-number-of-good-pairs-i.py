class Solution(object):
    def numberOfPairs(self, n1, n2, k):
        c=0
        for i in n1:
            for j in n2:
                if i%(j*k)==0:
                    c+=1
        return c
                    