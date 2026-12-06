class Solution:
    def isPalindrome(self, s: str) -> bool:
        # remove white spaces
        s = s.strip()

        # remove punctuation
        clean = ""
        for c in s:
            if c.isalnum():
                clean += c.lower()

        # check if the string equals the reverse of itself
        return clean == clean[::-1]