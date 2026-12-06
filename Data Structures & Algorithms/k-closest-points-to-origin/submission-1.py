class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        pq = []
        for point in points:
            heapq.heappush_max(pq, (point[0]**2 + point[1]**2, point))
            if len(pq) > k:
                heapq.heappop_max(pq)
        
        return [cord for dist, cord in pq]
        