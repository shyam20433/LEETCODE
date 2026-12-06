class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        adj=defaultdict(list)
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        visited=set()
        visited.add(source)
        print(adj)
        ans=False
        def dfs(node):
            nonlocal ans
            print(node)
            if node==destination:
                ans=True
                return
            visited.add(node)
            for neigh in adj[node]:
                if neigh not in visited:
                    dfs(neigh)
        dfs(source)
        return ans

            
        