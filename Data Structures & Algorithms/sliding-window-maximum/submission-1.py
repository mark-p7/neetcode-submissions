import heapq
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        heap = []
        left, right = 0, -1
        o = []
        for i in range(0, k):
            heapq.heappush_max(heap, (nums[i], i))
            right += 1
        
        while right < len(nums):
            heapq.heappush_max(heap, (nums[right], right))
            while heap[0][1] < left:
                heapq.heappop_max(heap)
            right += 1
            left += 1
            o.append(heap[0][0])
        
        return o;

