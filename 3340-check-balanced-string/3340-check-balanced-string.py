class Solution(object):
    def isBalanced(self, num):
        e=0
        o=0
        for i in range(0,len(num)):
            r=int(num[i])
            if i%2==0:
                e+=r
            else:
                o+=r
        if o==e:
            return True
        else:
            return False

        