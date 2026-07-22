"""
idea: maintain a heap to keep track of pair of points with shortest distance (thank you souw chuan for heap idea), then DSU for components
"""

import heapq

class Point:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z
    
    @staticmethod
    def get_dist_sq(p1, p2):
        return (p1.x - p2.x) ** 2 + (p1.y - p2.y) ** 2 + (p1.z - p2.z) ** 2
    
class DSU:
    def __init__(self, points):
        self.parent = {p: p for p in points}
        self.rank = {p: 0 for p in points}

    def find(self, p):
        if self.parent[p] != p:
            self.parent[p] = self.find(self.parent[p])

        return self.parent[p]

    def union(self, p1, p2):
        r1 = self.find(p1)
        r2 = self.find(p2)

        if r1 != r2:
            if self.rank[r1] < self.rank[r2]:
                self.parent[r1] = r2
            elif self.rank[r1] > self.rank[r2]:
                self.parent[r2] = r1
            else:
                self.parent[r2] = r1
                self.rank[r1] += 1
    
    def find_product_of_largest_three(self):
        # make sure all nodes have the same group representative
        for p in self.parent.keys():
            self.find(p)
        
        groups = {}
        for group in self.parent.values():
            if group not in groups:
                groups[group] = 1
            else:
                groups[group] += 1
            
        group_sizes = sorted(list(groups.values()), reverse=True)
        return group_sizes[0] * group_sizes[1] * group_sizes[2] # assuming there will always be at least 3 groups
    
with open("day8/day8input.txt", 'r') as file:
    lines = file.readlines()
    points = []

    for line in lines:
        x, y, z = map(int, line.strip().split(','))
        points.append(Point(x, y, z))

    heap = []
    for i in range(len(points)):
        for j in range(i+1, len(points)):
            heapq.heappush(heap, (Point.get_dist_sq(points[i], points[j]), points[i], points[j]))

    dsu = DSU(points)
    for _ in range(1000):
        _, p1, p2 = heapq.heappop(heap)
        dsu.union(p1, p2)

    print(dsu.find_product_of_largest_three())