class Solution(object):
    def earliestTime(self, tasks):
        k=[]
        for i in range(len(tasks)):
            s=0
            for j in tasks[i]:
                s+=j
            k.append(s)
        return min(k)
                

        