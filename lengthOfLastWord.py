# 58. Length of Last Word



class Solution(object):
    def lengthOfLastWord(self, s):
        sarr = s.split()
        return len(sarr[-1])   