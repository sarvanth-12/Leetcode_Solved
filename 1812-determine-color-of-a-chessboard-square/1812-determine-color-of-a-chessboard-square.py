class Solution(object):
    def squareIsWhite(self, c):
        l="aceg"
        q,w=c
        if q in l :
            if int(w)%2!=0:
                return False
            else:
                return True
        else:
            if int(w)%2!=0:
                return True
            else:
                return False

        