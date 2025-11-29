from collections import namedtuple
from heapq import heappush, heappop

DistPred = namedtuple("DistPred", ["dist", "pred"])
INF = float("inf")


def dijkstra(G, s):
    """Uses Dijkstra algorithm to compute shortest paths between source s and all other nodes in G.

    Args:
        G (list): the matrix representation of weights
        s (int): the index of the source node
    Returns:
        A table containing distances and predecessors of each node
    """
    table = [DistPred(INF, None)]*len(G)
    table[s] = DistPred(0, None)
    pq = []
    visited = set({})
    for i, u in enumerate(G):
        heappush(pq, (table[i].dist, i))
    while pq:
        _, u = heappop(pq)
        if u in visited:
            continue
        visited.add(u)
        row = G[u]
        for i, weight in enumerate(row):
            if weight < INF:
                new_dist = table[u].dist + weight
                if table[i].dist > new_dist:
                    table[i] = DistPred(new_dist, u)
                    heappush(pq, (new_dist, i))
    return table

def main():
    
    G = [
        [INF, 1, INF, INF],
        [INF, INF, 2, INF],
        [INF, INF, INF, 2],
        [3, INF, INF, INF]
    ]
    d = dijkstra(G,0)
    
    print(f"{'u':^8}{'d':^8}{'p':^8}")
    for i, u in enumerate(d):
        print(f"{i:^8}{u[0]:^8}{(u[1] if u[1] is not None else ""):^8}")


if __name__ == "__main__":
    main()
