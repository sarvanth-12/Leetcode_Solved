class Solution(object):
    def fizzBuzz(self, n):
        a=[]
        for i in range(1,n+1):
            if i%3==0 and i%5==0:
                a.append(str("FizzBuzz"))
            elif i%3==0 :
                a.append(str("Fizz"))
            elif i%5==0:
                a.append(str("Buzz"))
            else:
                a.append(str(i))
        return (a)
                