class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n = len(digits)
        j = n
        while j > 0 and digits[j-1] == 9:
            j -= 1
        
        if j == n:
            digits[n-1] += 1
            return digits
        elif j == 0:
            return [1] + [0] * n
        else:
            digits[j-1] += 1
            return digits[0:j] + [0] * (n-j)
            