import argparse
from utils.utils import *

def main(I, O, T, K, H):

    nodes, edges = polar_graph(I, O, T, K, H)
    adj = build_adj(nodes, edges)

    start = (H - 1) * K + 0        # outermost-right
    goal  = (H - 1) * K + (K - 1)  # outermost-left

    dist, prev = dijkstra(adj, start, goal)
    shortest_path = reconstruct(prev, start, goal)
    length = dist[goal]

    print(f"Start node: {start}")
    print(f"Goal node: {goal}")
    print(f"Shortest path: {shortest_path}")
    print(f"Path length: {length}")

    plot_polar_graph(nodes, edges, K, H, I, O, T, shortest_path)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compute shortest path in polar grid")
    parser.add_argument('-I', type=float, default=7, help='inner radius')
    parser.add_argument('-O', type=float, default=10, help='outer radius')
    parser.add_argument('-T', type=float, default=180, help='total angle in degrees')
    parser.add_argument('-K', type=int, default=128, help='number of angular divisions')
    parser.add_argument('-H', type=int, default=24, help='number of radial divisions')
    args = parser.parse_args()
    main(args.I, args.O, args.T, args.K, args.H)