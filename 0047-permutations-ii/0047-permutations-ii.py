from itertools import permutations
class Solution(object):
    def permuteUnique(self, nums):
        n=[]
        for i in permutations(nums):
                n.append(i)
        return list(set(n))