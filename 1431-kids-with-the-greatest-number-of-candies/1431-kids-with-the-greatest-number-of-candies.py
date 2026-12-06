class Solution(object):
    def kidsWithCandies(self, candies, t):
        m=max(candies)
        q=[]
        for i in range(len(candies)):
            if candies[i]+t<m:
                q.append(False)
            else:
                q.append(True)
        return q
                
        