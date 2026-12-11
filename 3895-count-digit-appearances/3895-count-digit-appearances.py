class Solution(object):
    def countDigitOccurrences(self, nums, digit):
        m="".join(map(str,nums))
        c=0
        for i in m:
            if i==str(digit):
                c+=1
        return c

        