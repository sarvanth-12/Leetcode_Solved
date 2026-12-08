class Solution(object):
    def finalValueAfterOperations(self, o):
        s=0
        for i in range(len(o)):
            if o[i]=="--X" or o[i]=="X--":
                s-=1
            elif o[i]=="X--":
                s-=1
            elif o[i]=="X++" or o[i]=="++X":
                s+=1
        return s
        