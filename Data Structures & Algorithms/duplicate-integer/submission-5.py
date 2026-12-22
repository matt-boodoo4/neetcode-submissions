class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        freqCheck = []
        # O(n) - constant time
        # O(n) - constant space 
        # loop through all nums, and use a list to check if the value is present. 
        # a dictionary can be used as well ( hashmap )
        
        for num in nums:
            if num not in freqCheck:
                freqCheck.append(num)
            else:
                return True
        return False
        