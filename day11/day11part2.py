from collections import deque

def parse_line(line):
    line = line.strip()
    if not line:
        return None, []
    key, _, nodes = line.partition(':')
    # Clean up node list and filter out empty strings
    node_list = [n.strip() for n in nodes.strip().split(' ') if n.strip()]
    return key.strip(), node_list

def kahns_topological_sort(adj_list):
    # 1. Gather all unique nodes in the graph
    all_nodes = set(adj_list.keys())
    for targets in adj_list.values():
        all_nodes.update(targets)
        
    # 2. Compute in-degrees for all unique nodes
    in_degree = {u: 0 for u in all_nodes}
    for u in adj_list:
        for v in adj_list[u]:
            in_degree[v] += 1
            
    # 3. Queue nodes with 0 in-degree
    queue = deque([u for u in in_degree if in_degree[u] == 0])
    topo_order = []
    
    # 4. Process the queue
    while queue:
        u = queue.popleft()
        topo_order.append(u)
        
        if u in adj_list:
            for v in adj_list[u]:
                in_degree[v] -= 1
                if in_degree[v] == 0:
                    queue.append(v)
                
    # Check for cycles
    if len(topo_order) != len(all_nodes):
        raise ValueError("Graph has a cycle! Topological sort not possible.")
        
    return topo_order

def dfs(u, dest, adj, visited):
    if u == dest:
        return 1
    if u in visited and visited[u] != -1:
        return visited[u]

    total = 0
    # Guard against nodes that have no outgoing edges (not in adj_list)
    if u in adj:
        for v in adj[u]:
            total += dfs(v, dest, adj, visited)

    visited[u] = total
    return total

def countPaths(adj, src, dest):
    # Gather all unique nodes to initialize memoization dictionary
    all_nodes = set(adj.keys())
    for targets in adj.values():
        all_nodes.update(targets)
        
    visited = {u: -1 for u in all_nodes}
    return dfs(src, dest, adj, visited)

# Main Execution
with open("day11/day11input.txt", 'r') as file:
    lines = file.readlines()

adj_list = {}
for line in lines:
    parsed = parse_line(line)
    if parsed[0]:  # Skip empty lines
        key, nodes = parsed
        adj_list[key] = nodes

# Pass only the adjacency list (node count is computed dynamically inside)
topo = kahns_topological_sort(adj_list)

# Fixed syntax for finding list indexes
if topo.index("dac") < topo.index("fft"):
    print(countPaths(adj_list, "svr", "dac") * countPaths(adj_list, "dac", "fft") * countPaths(adj_list, "fft", "out"))
else:
    print(countPaths(adj_list, "svr", "fft") * countPaths(adj_list, "fft", "dac") * countPaths(adj_list, "dac", "out"))
