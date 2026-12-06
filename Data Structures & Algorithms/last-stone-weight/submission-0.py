class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        pq = stones
        heapq.heapify_max(pq)

        while len(pq) > 1:
            x = heapq.heappop_max(pq)
            y = heapq.heappop_max(pq)
            if x-y != 0:
                heapq.heappush_max(pq, abs(x-y))
        
        if len(pq) > 0:
            return pq[0]
        else:
            return 0
        