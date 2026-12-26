class Solution(object):
    def busyStudent(self, st, et, qt):
        c=0
        for i in range(len(st)):
            if st[i]<=qt<=et[i]:
                c+=1
        return c