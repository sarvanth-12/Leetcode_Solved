import math
class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        odd=n**2
        eve=n**2+n
        k=math.gcd(odd,eve)
        return k