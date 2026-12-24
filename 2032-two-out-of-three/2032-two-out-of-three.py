class Solution(object):
    def twoOutOfThree(self, n1, n2, n3):
        n1=set(n1)
        n2=set(n2)
        n3=set(n3)
        return list(n1&n2| n2&n3|n3&n1)