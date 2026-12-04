class Solution(object):
    def numJewelsInStones(self, jewels, stones):
        c=0
        for i in range(0,len(jewels)):
            if jewels[i] in stones:
                c+=stones.count(jewels[i])
        return c
        