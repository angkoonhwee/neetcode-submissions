class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqMap = {}

        for num in nums:
            if num in freqMap:
                freqMap[num] += 1
            else:
                freqMap[num] = 1
        
        heap = [(val, key) for key, val in freqMap.items()]
        heapq.heapify_max(heap)

        res = []
        for i in range(k):
            res.append(heapq.heappop_max(heap)[1])
        return res