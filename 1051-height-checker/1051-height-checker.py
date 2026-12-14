class Solution(object):
    def heightChecker(self, heights):
        c=0
        k=sorted(heights)
        for i in range(len(heights)):
            if heights[i]!=k[i]:
                c+=1
        return c
        