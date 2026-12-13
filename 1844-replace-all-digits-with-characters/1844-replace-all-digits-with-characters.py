class Solution(object):
    def replaceDigits(self, s):
        w=""
        for i in range(len(s)):
            if ord(s[i])>=97 and ord(s[i])<=122:
                w+=s[i]
            else:
                q=chr(ord(s[i-1])+int(s[i]))
                w+=q
        return w