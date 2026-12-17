class Solution(object):
    def canConstruct(self, r, m):
        c=0
        for i in r:
            if r.count(i)<=m.count(i):
                c=1
            else:
                c=0
                return False
        return True
        