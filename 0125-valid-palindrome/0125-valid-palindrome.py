class Solution:
    def isPalindrome(self, s: str) -> bool:
        l=0
        r=len(s)-1
        p=True
        while (l<r):
            while l<r and not s[l].isalnum():
                l+=1
            while l<r and not  s[r].isalnum():
                r-=1
            if s[l].lower()!=s[r].lower():
                p=False
            l+=1
            r-=1
                
            
        if p:
            return True
        else:
            return False