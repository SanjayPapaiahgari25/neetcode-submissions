class Solution:
    def isPalindrome(self, s: str) -> bool:
        lo = 0
        hi = len(s) - 1

        while lo < hi:
            if not s[lo].lower().isalnum():
                lo += 1
            elif not s[hi].lower().isalnum():
                hi -= 1
            elif s[lo].lower() == s[hi].lower():
                lo += 1
                hi -= 1
            else:
                return False
        return True
        