class Solution(object):
    def removeZeros(self, n):
        s=str(n)
        k=""
        for i in s:
            if i !="0":
                k+=i
        return int(k)