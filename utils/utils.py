import matplotlib.pyplot as plt
import math
import heapq

def polar_graph(I, O, T, K, H):
    """
    Build a weighted undirected graph for a polar grid sector.
    Returns:
        nodes : list of node ids
        edges : list of (u, v, w) tuples, where w is the Euclidean distance
    """
    T_rad = math.radians(T)
    dtheta = T_rad / (K - 1)
    dr = (O - I) / (H - 1)
    
    radii  = [I + i * dr for i in range(H)]
    thetas = [j * dtheta for j in range(K)]
    node_id = lambda i, j: i * K + j

    nodes = [node_id(i, j) for i in range(H) for j in range(K)]
    edges = []

    adjacent_offsets = [(-1,-1), (-1,0), (-1,1),
                        ( 0,-1),          ( 0,1),
                        ( 1,-1), ( 1,0),  ( 1,1)]

    for i in range(H):
        for j in range(K):
            nid = node_id(i, j)
            r_i = radii[i]
            for di, dj in adjacent_offsets:
                ii, jj = i + di, j + dj
                if not (0 <= ii < H and 0 <= jj < K): # out of bounds
                    continue
                neighbor_nid = node_id(ii, jj)
                if neighbor_nid < nid:  # avoid duplicate undirected edges
                    continue
                r_j = radii[ii]
                dth = abs(jj - j) * dtheta
                # compute Euclidean distance using law of cosines
                w = math.sqrt(r_i**2 + r_j**2 - 2*r_i*r_j*math.cos(dth))
                edges.append((nid, neighbor_nid, w))

    return nodes, edges

def build_adj(nodes, edges, directed=False):
    adj = {u: [] for u in nodes}
    for u, v, w in edges:
        adj[u].append((v, w))
        if not directed:
            adj[v].append((u, w))
    return adj

def dijkstra(adj, start, goal=None):
    INF = float("inf")
    dist = {u: INF for u in adj}
    prev = {}
    dist[start] = 0.0
    pq = [(0.0, start)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        if goal is not None and u == goal:  # early exit
            break
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heapq.heappush(pq, (nd, v))
    return dist, prev

def reconstruct(prev, start, goal):
    if goal not in prev and goal != start:
        return None
    path = [goal]
    while path[-1] != start:
        path.append(prev[path[-1]])
    path.reverse()
    return path

def plot_polar_graph(nodes, edges, K, H, I, O, T, shortest_path=None):
    """
    Plots the polar graph with optional shortest path highlighted.
    """
    T_rad = math.radians(T)
    dtheta = T_rad / (K - 1)
    dr = (O - I) / (H - 1)

    # Map node id to (r, theta)
    node_pos = {}
    for i in range(H):
        for j in range(K):
            nid = i * K + j
            r = I + i * dr
            theta = j * dtheta
            node_pos[nid] = (r, theta)

    fig, ax = plt.subplots(subplot_kw={'projection': 'polar'})
    ax.set_theta_direction(1)
    ax.set_theta_offset(0)
    ax.set_ylim(0, O)
    ax.set_thetamin(0)
    ax.set_thetamax(T)

    # Plot all edges in gray
    for u, v, _ in edges:
        r1, th1 = node_pos[u]
        r2, th2 = node_pos[v]
        ax.plot([th1, th2], [r1, r2], color='lightgray', linewidth=2, zorder=1)

    # Plot shortest path edges in red if provided
    if shortest_path:
        for i in range(len(shortest_path) - 1):
            u, v = shortest_path[i], shortest_path[i + 1]
            r1, th1 = node_pos[u]
            r2, th2 = node_pos[v]
            ax.plot([th1, th2], [r1, r2], color='red', linewidth=4, zorder=3)

    # Plot all nodes
    rs = [node_pos[n][0] for n in nodes]
    thetas = [node_pos[n][1] for n in nodes]
    ax.scatter(thetas, rs, color='blue', s=5, zorder=2)

    # Highlight start and goal nodes if path provided
    if shortest_path:
        start_r, start_th = node_pos[shortest_path[0]]
        goal_r, goal_th = node_pos[shortest_path[-1]]
        ax.scatter([start_th], [start_r], color='green', s=500, marker='o', zorder=4, label='Start')
        ax.scatter([goal_th], [goal_r], color='orange', s=500, marker='o', zorder=4, label='Goal')
    ax.legend(fontsize=24)

    plt.show()