class Solution(object):
    def scoreValidator(self, e):
        s=0
        c=0
        for i in e:
            if c<10:
                if i=="W":
                    c+=1
                elif i=="1" or i=="NB" or i=="WD":
                    s+=1
                elif i=="2":
                    s+=2
                elif i=="3":
                    s+=3
                elif i=="4":
                    s+=4
                elif i=="6":
                    s+=6
            else:
                return s,c
        return s,c

