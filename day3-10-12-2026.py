#38. Count and Say
class Solution:
    def countAndSay(self, n):
        s = "1"
        for i in range(n - 1):
            ans = ""
            count = 1
            for j in range(1, len(s)):
                if s[j] == s[j-1]:
                    count += 1
                else:
                    ans += str(count) + s[j-1]
                    count = 1
            ans += str(count) + s[-1]
            s = ans
        return s
#121. Best Time to Buy and Sell Stock
    
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]
        max_profit = 0
        for price in prices[1:]:
            max_profit = max(max_profit, price - min_price)
            min_price = min(min_price, price)       
        return max_profit

#2011. Final Value of Variable After Performing Operations
class Solution:
    def finalValueAfterOperations(self, operations: list[str]) -> int:
        x=0
        for i in range(len(operations)):
            if '+' in operations[i]:
                x+=1
            else:
                x-=1
        return x
#1528. Shuffle String
class Solution:
    def restoreString(self, s: str, indices: List[int]) -> str:
        result = [''] * len(s)
        for i in range(len(s)):
            result[indices[i]] = s[i]
        return ''.join(result)
#1512. Number of Good Pairs
class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        count = 0
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] == nums[j]:
                    count += 1
        return count













    
