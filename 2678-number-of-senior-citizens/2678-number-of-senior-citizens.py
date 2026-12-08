class Solution(object):
    def countSeniors(self, details):
        c=0
        for i in details:
            k=i[11]+i[12]
            if int(k)>60:
                c+=1
        return c

        