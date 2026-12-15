class Solution(object):
    def findDifference(self, num1, num2):
        k=[]
        l=[]
        s=[]
        for i in range(len(num1)):
            if num1[i] not in num2:
                k.append(num1[i])
        for i in range(len(num2)):
            if num2[i] not in num1:
                l.append(num2[i])
        s.append(list(set(k)))
        s.append(list(set(l)))
        return s
        
        