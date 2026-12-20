class Solution(object):
    def strStr(self, haystack, needle):
        """
        :type haystack: str
        :type needle: str
        :rtype: int
        """
        #return haystack.find(needle) easy method
        len_needle=len(needle)
        if needle in haystack:
            needle_in_haystack=""
            for i in range(len(haystack)):
                if haystack[i:i+len_needle]==needle:
                    return i
        else:
            return -1