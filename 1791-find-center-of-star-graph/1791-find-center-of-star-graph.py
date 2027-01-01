class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        for i in range(0,3,1):
            for j in range(0,3,1):
                if edges[i][j] in edges[i+1]:
                    return edges[i][j]
        