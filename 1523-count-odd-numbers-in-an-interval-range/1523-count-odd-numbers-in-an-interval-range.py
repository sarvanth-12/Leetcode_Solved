class Solution(object):
    def countOdds(self, low, high):
        if low%2==0:
            low+=1
        if high%2==0:
            high-=1
        k=((high-low)//2)+1
        return k

        