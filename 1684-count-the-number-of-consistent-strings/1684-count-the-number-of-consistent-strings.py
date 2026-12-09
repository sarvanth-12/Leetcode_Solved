class Solution(object):
    def countConsistentStrings(self, allowed, words):
        q=[]
        for i in range(len(words)):
            for j in range(len(words[i])):
                if words[i][j] not in allowed:
                    q.append(words[i])
                    break
        return len(words)-len(q)