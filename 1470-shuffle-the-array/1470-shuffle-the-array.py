class Solution(object):
    def shuffle(self, nums, n):
        q=[]
        w=[]
        for i in nums:
            if len(q)<n:
                q.append(i)
            else:
                w.append(i)
        i=0
        e=[]
        while i<=len(q)-1:
            e.append(q[i])
            e.append(w[i])
            i+=1
        return e