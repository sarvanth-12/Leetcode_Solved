class Solution(object):
    def xorOperation(self, n, start):
        a=[]
        for i in range(start,start+2*n,2):
            if len(a)<n :
                a.append(i)
        print(a)
        s=0
        for i in a:
            s^=i
        return s

                


        