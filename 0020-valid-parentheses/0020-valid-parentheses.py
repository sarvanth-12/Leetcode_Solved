class Solution(object):
    def isValid(self, s):
        k=[]
        if len(s)<=1:
            return False
        for i in s:
            if i=="{" or i=="(" or i=="[":
                k.append(i)
            else:
                if len(k)==0:
                    return False
                q=k.pop()
                if (q!="(" and i==")") or (q!="{" and i=="}") or (q!="[" and i=="]"):
                    return False
        if len(k)==0:
            return True
        else:
            return False