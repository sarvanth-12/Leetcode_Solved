class Solution(object):
    def mostWordsFound(self, s):
        q=[]
        for i in s:
            k=len(i.split())
            q.append(k)
        return max(q)