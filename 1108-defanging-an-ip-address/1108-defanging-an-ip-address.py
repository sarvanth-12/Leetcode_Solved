class Solution(object):
    def defangIPaddr(self, address):
        f=address.replace(".","[.]")
        return f
        