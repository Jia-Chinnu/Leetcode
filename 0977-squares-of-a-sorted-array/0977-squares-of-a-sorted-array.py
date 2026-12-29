class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        res=[]
        neg=[]
        for i in nums:
            if i<0:
                neg.append(i*i)
            else:
                res.append(i*i)
        mes=[]
        left=0
        right =0
        neg.sort()
        
        while left<len(neg) and right<len(res):
            if neg[left]<=res[right]:
                mes.append(neg[left])
                left+=1
            elif res[right]<neg[left]:
                mes.append(res[right])
                right+=1
        while left<len(neg):
            mes.append(neg[left])
            left+=1
        while right<len(res):
            mes.append(res[right])
            right+=1
        return mes


            
