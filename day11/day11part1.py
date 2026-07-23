def parse_line(line):
    line = line.strip()
    key, _, nodes = line.partition(':')

    return key.strip(), nodes.strip().split(' ')

def dfs(u, dest, adj, visited):
    if u == dest:
        return 1
    if visited[u] != -1:
        return visited[u]

    total = 0
    for v in adj[u]:
        total += dfs(v, dest, adj, visited)

    visited[u] = total
    return total

def countPaths(adj, src, dest):
    # visited[u] stores the number of paths from u to dest, once computed
    visited = {u: -1 for u in (adj.keys())}

    return dfs(src, dest, adj, visited)

with open("day11/day11input.txt", 'r') as file:
    lines = file.readlines()

    adj_list = {}

    for line in lines:
        key, nodes = parse_line(line)

        adj_list[key] = []

        for node in nodes:
            adj_list[key].append(node)

    print(countPaths(adj_list, "you", "out"))