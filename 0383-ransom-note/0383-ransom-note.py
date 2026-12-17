class Solution(object):
    def canConstruct(self, r, m):
        q=[]
        for i in r:
            if i not in q:
                if r.count(i)>m.count(i):
                    return False
            q.append(i)
        return True