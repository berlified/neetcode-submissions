class Solution:
    def twoSum(self, nums : List[int], target: int) -> List[int] :

        donePart = {}

        for i, num in enumerate(nums):
            complement = target - num

            if complement in donePart:
                return [donePart[complement], i]

            donePart[num] = i