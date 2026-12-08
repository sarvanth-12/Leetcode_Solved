class Solution(object):
    def sortPeople(self, names, heights):
        k=sorted(zip(names,heights),key=itemgetter(1),reverse=True)
        p=[]
        for i,j in k:
            p.append(i)
        return p