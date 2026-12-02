import heapq

class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        
        peak = {(0,0):grid[0][0]} # (i,j) : peak
        heap = [(0,0,0)] # (peak, i, j)
        dirs = [(-1,0),(0,1),(1,0),(0,-1)]
        rows = len(grid)
        cols = len(grid[0])

        while heap:
            pk,i,j = heapq.heappop(heap)

            if pk > peak.get((i,j),float("inf")):
                continue
            

            for dr,dc in dirs:
                nr,nc = i+dr,j+dc
                if 0 <= nr < rows and 0<= nc < cols:
                    if peak.get((nr,nc),float('inf')) > max(peak[(i,j)],grid[nr][nc]):
                        
                        peak[(nr,nc)] = max(peak[(i,j)],grid[nr][nc])
                        heapq.heappush(heap,(peak[(nr,nc)],nr,nc))
            

        return peak[(rows-1,cols-1)]


            

