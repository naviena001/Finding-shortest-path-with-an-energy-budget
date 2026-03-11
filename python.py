import heapq
import os
import json



ENERGY_BUDGET = 287932
START_NODE = '1'
GOAL_NODE = '50'


def load_data():
    base = os.path.dirname(__file__)

    with open(os.path.join(base, "G.json"), "r") as f:
        G = json.load(f)

    with open(os.path.join(base, "Dist.json"), "r") as f:
        Dist = json.load(f)

    with open(os.path.join(base, "Cost.json"), "r") as f:
        Cost = json.load(f)

    return G, Dist, Cost


def uniform_cost_search(G, Dist, Cost):
    """
    Uniform Cost Search with energy constraint
    """

    # Priority queue: (total_distance, node, total_energy, path)
    pq = []
    heapq.heappush(pq, (0, START_NODE, 0, [START_NODE]))

    # Track best energy seen for each node
    best_energy = {}

    while pq:
        total_dist, node, total_energy, path = heapq.heappop(pq)

        # Goal check
        if node == GOAL_NODE:
            return path, total_dist, total_energy

        # Skip if we already reached this node with less energy
        if node in best_energy and total_energy >= best_energy[node]:
            continue

        best_energy[node] = total_energy

        # Expand neighbors
        for neighbor in G[node]:
            edge_key = node + ',' + neighbor

            new_dist = total_dist + Dist[edge_key]
            new_energy = total_energy + Cost[edge_key]

            # Energy constraint check
            if new_energy <= ENERGY_BUDGET:
                heapq.heappush(
                    pq,
                    (new_dist, neighbor, new_energy, path + [neighbor])
                )

    return None, None, None


def print_output(path, distance, energy):
    """
    Print output in required format
    """
    if path is None:
        print("No feasible path found.")
        return

    path_str = "->".join(path)

    print(f"Shortest path: {path_str}.")
    print(f"Shortest distance: {distance}.")
    print(f"Total energy cost: {energy}.")


def main():
    G, Dist, Cost = load_data()

    path, distance, energy = uniform_cost_search(G, Dist, Cost)

    print_output(path, distance, energy)


if __name__ == "__main__":
    main()