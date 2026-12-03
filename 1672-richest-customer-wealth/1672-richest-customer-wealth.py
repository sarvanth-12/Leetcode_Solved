class Solution(object):
    def maximumWealth(self, accounts):
        m=0
        for i in range(len(accounts)):
            if sum(accounts[i])>m:
                m=sum(accounts[i])
        return m

        