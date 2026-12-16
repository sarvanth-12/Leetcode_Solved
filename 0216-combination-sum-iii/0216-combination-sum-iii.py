class Solution(object):
    def combinationSum3(self, k, n):
        q=[1,2,3,4,5,6,7,8,9]
        w=[]
        for i in combinations(q,k):
            if sum(i)==n:
                w.append(list(i))
        return w
