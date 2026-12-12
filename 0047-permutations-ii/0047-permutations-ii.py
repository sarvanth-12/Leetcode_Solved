from itertools import permutations
class Solution(object):
    def permuteUnique(self, nums):
        n=[]
        for i in permutations(nums):
            if i not in n:
                n.append(i)
        return n