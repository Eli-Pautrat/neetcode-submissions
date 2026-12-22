class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = ("".join(char for char in s if char.isalnum())).lower().replace(" ", "")
        first_half = clean[:(len(clean)//2)]
        second_half = clean[(len(clean)//2) + (len(clean) % 2):]
        print(clean)
        if first_half == second_half[::-1]:
            return True
        else:
            return False
