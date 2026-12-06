class Solution(object):
    def interpret(self, command):
        o=command.replace("()","o")
        a=o.replace("(al)","al")
        return a

        