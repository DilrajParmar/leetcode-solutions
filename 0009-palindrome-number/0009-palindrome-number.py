class Solution(object):
    def isPalindrome(self, x):
        number=str(x)
        palindrome=[]
        palindrome2=[]
        count=-1
        for i in number:
            palindrome.append(i)
        for i in palindrome:
            value=palindrome[count]
            palindrome2.append(value)
            count-=1
        if palindrome2==palindrome:
            return True
        else:
            return False