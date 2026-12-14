class Solution(object):
    def transpose(self, m):
        k=[]
        for i in range(len(m[0])):
            num=[]
            for j in range(len(m)):
                
                num.append(m[j][i])
            k.append(num)
        return k
