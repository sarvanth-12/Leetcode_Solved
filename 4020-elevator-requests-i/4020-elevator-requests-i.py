class Solution(object):
    def elevatorRequests(self, n, r):
        s=0
        t=0
        for i in r:
            s+=abs(i-t)
            t=i
        return s