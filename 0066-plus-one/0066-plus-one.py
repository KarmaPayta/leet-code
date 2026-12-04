class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        num = int("".join(str(d) for d in digits))
        num += 1
        return [int(c) for c in str(num)]