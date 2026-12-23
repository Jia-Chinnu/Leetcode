class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
       left=0
       right=len(numbers)-1
       while left<right:
        sumi=numbers[right]+numbers[left]
        if sumi==target:
            return left+1,right+1
            left+=1
            right-=1
        elif sumi<target:
            left+=1
        else:
            right-=1
