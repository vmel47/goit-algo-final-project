import heapq
import networkx as nx
import matplotlib.pyplot as plt


# Створення власного зваженого графа
G = nx.Graph()
edges = [
    ("A", "B", 4),
    ("A", "C", 2),
    ("B", "C", 1),
    ("B", "D", 5),
    ("C", "D", 8),
    ("C", "E", 10),
    ("D", "E", 2),
    ("D", "F", 6),
    ("E", "F", 2),
]
for u, v, w in edges:
    G.add_edge(u, v, weight=w)


# Реалізація алгоритму Дейкстри з бінарною купою
def dijkstra(graph: nx.Graph, start):
    shortest_paths = {v: float("infinity") for v in graph.nodes}
    shortest_paths[start] = 0

    # (distance, vertex)
    priority_queue = [(0, start)]

    while priority_queue:
        current_dist, current_vertex = heapq.heappop(priority_queue)

        # якщо це "застарілий" запис у купі — пропускаємо
        if current_dist > shortest_paths[current_vertex]:
            continue

        # проходимо сусідів
        for neighbor in graph.neighbors(current_vertex):
            w = graph[current_vertex][neighbor].get("weight", 1)
            new_dist = current_dist + w

            if new_dist < shortest_paths[neighbor]:
                shortest_paths[neighbor] = new_dist
                heapq.heappush(priority_queue, (new_dist, neighbor))

    return shortest_paths


shortest_paths = dijkstra(G, "A")
print(shortest_paths)

pos = nx.spring_layout(G, seed=42)
nx.draw_networkx_nodes(G, pos, node_size=700)
nx.draw_networkx_edges(G, pos, width=2)
edge_labels = nx.get_edge_attributes(G, "weight")
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
nx.draw_networkx_labels(G, pos, font_size=18, font_family="sans-serif")

plt.axis("off")
plt.show()
