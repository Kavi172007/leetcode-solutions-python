#1.Two Sum
class Solution:
    def twoSum(self, nums, target):
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]

#9.Palindrome Number

class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        num = x
        rev = 0
        while num > 0:
            digit = num % 10
            rev = rev * 10 + digit
            num = num // 10
        return x == rev
    
#344.Reverse String

class Solution:
    def reverseString(self, s: list[str]) -> None:
        s.reverse()

#20. Valid Parentheses

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for ch in s:
            if ch == '(':
                stack.append(')')
            elif ch == '[':
                stack.append(']')
            elif ch == '{':
                stack.append('}')
            else:
                if not stack:
                    return False
                if stack.pop() != ch:
                    return False
        return len(stack) == 0

#125 – Valid Palindrome

class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        new = ""
        for ch in s:
            if ch.isalnum():
                new = new + ch
        rev = new[::-1]
        return new == rev







