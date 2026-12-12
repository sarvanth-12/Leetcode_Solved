from itertools import permutations
class Solution(object):
    def permute(self, nums):
        k=[]
        for i in permutations(nums):
            k.append(i)
        return k

        
        