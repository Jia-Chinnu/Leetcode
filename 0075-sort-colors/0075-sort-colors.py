class Solution:
    def sortColors(self, arr: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        left=0
        mid=0
        right=len(arr)-1
        while mid<=right:
            if arr[mid]==1:
                mid+=1
        
            elif arr[mid]==0:
                arr[left],arr[mid]=arr[mid],arr[left]
                left+=1
                mid+=1
            else:
                arr[right],arr[mid]=arr[mid],arr[right]
    
                right-=1
        return arr
        