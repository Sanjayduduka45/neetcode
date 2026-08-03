from collections import Counter
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
    #   freq={
    #   }
    #   for num in nums:
    #     freq[num]=freq.get(num,0)+1
    #     if freq[num]> len(nums)//2:
    #         return num
        freq=Counter(nums)
        return max(freq,key=freq.get)
