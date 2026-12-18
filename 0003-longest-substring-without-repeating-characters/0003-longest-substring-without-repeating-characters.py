class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        longest_substring=None
        substring=""
        for i in s:
            if i in substring:
                substring_splice=substring.rfind(i)
                substring=substring[substring_splice+1:]
                substring+=i
            else:
                substring+=i
            if longest_substring==None or longest_substring<len(substring):
                longest_substring=len(substring)
        if longest_substring==None:
            longest_substring=0
        return longest_substring