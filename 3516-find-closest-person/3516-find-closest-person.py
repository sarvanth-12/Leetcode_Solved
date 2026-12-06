class Solution(object):
    def findClosest(self, x, y, z):
        while(1):
            if x==z and y==z:
                return 0
            if x==z:
                return 1
            if y==z:
                return 2
            if x<z:
                x+=1
            if y>z:
                y-=1
            if x>z:
                x-=1
            if y<z:
                y+=1

        


        