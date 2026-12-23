class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        cm=2
        unique=2
        officer=1
        while cm<len(nums):
            if nums[cm]==nums[officer-1]:
                cm+=1
                continue
            nums[officer+1]=nums[cm]
            officer+=1
            cm+=1
            unique+=1
        return unique
