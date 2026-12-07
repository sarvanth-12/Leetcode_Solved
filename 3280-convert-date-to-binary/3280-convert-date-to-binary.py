class Solution(object):
    def convertDateToBinary(self, date):
        k=date.split("-")
        for i in range(len(k)):
            k[i]=bin(int(k[i]))[2:]
        return "-".join(k)
        