class Solution(object):
    def evenOddBit(self, n):
        n=bin(n)[2::]
        n=n[::-1]
        e=0
        o=0
        for i in range(len(n)):
            if i%2==0 and n[i]=="1":
                e+=1
            if i%2==1 and n[i]=="1":
                o+=1
        return e,o

            