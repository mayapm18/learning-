#https://leetcode.com/problems/min-cost-to-connect-all-points/?envType=problem-list-v2&envId=minimum-spanning-tree

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        def dist(a,b):
            distance= abs(a[0] - b[0]) + abs(a[1] - b[1])
            return distance

        edg_arr=[]

        for i in range(len(points)):
            for j in range(i+1,len(points)):
                d=dist(points[i],points[j])
                edg_arr.append((d,points[i], points[j]))
        
        edg_arr.sort()
        
        cost = 0
        for edge in edg_arr:
            if not_cycle(edge):
                cost += edg_arr[0]
            else:
                continue
        return cost