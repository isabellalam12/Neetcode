class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # total = running number of subarray sums = k
        total = 0 
        currSum = 0 
        # map of previous calculated subarray_sums {sum: count}
        previous_subsums = {0:1}
        for i in range(len(nums)): 
            currSum += nums[i] 
            lookup = currSum - k 
            substrings =  previous_subsums.get(lookup, 0)
            total += substrings
            previous_subsums[currSum] = previous_subsums.get(currSum, 0) + 1
            
        return total

                

        # return total 

        