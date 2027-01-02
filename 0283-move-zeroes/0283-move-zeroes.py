class Solution:
    def moveZeroes(self, arr: list[int]) -> None:
       left=0
       right=left+1
       while right<len(arr):
        if arr[left]==0 and arr[right]!=0:
            arr[left],arr[right]=arr[right],arr[left]
            left+=1
            right+=1
        elif arr[left]!=0:
            left+=1
            right+=1
        elif arr[right]==0:
            right+=1
       
        
       


        
        