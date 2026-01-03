import uuid
import heapq
from collections import deque

import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


# Темний і світлий кольори для градієнта
DARK_RGB = (20, 60, 90)
LIGHT_RGB = (135, 206, 250)


def generate_color(step: int, total_steps: int) -> str:
    # Генерує HEX-колір від темного до світлого залежно від кроку обходу.
    if total_steps <= 1:
        r, g, b = LIGHT_RGB
    else:
        t = step / (total_steps - 1)  # 0..1
        r = int(DARK_RGB[0] + (LIGHT_RGB[0] - DARK_RGB[0]) * t)
        g = int(DARK_RGB[1] + (LIGHT_RGB[1] - DARK_RGB[1]) * t)
        b = int(DARK_RGB[2] + (LIGHT_RGB[2] - DARK_RGB[2]) * t)
    return f"#{r:02x}{g:02x}{b:02x}"


def count_nodes_iter(root: Node) -> int:
    # Підрахунок кількості вузлів без рекурсії (черга).
    if root is None:
        return 0
    q = deque([root])
    n = 0
    while q:
        node = q.popleft()
        n += 1
        if node.left is not None:
            q.append(node.left)
        if node.right is not None:
            q.append(node.right)
    return n


def build_heap_tree_iter(heap_list) -> Node:
    # Побудова бінарного дерева з масиву купи БЕЗ рекурсії.
    if not heap_list:
        return None

    nodes = [Node(v) for v in heap_list]
    for i in range(len(nodes)):
        li = 2 * i + 1
        ri = 2 * i + 2
        if li < len(nodes):
            nodes[i].left = nodes[li]
        if ri < len(nodes):
            nodes[i].right = nodes[ri]
    return nodes[0]


def build_graph_pos_labels_iter(root: Node):
    g = nx.DiGraph()
    pos = {}
    labels = {}

    if root is None:
        return g, pos, labels

    q = deque([(root, 0.0, 0.0, 1)])  # (node, x, y, layer)
    pos[root.id] = (0.0, 0.0)

    while q:
        node, x, y, layer = q.popleft()

        g.add_node(node.id, label=node.val)
        labels[node.id] = node.val

        if node.left is not None:
            g.add_edge(node.id, node.left.id)
            lx = x - 1 / (2 ** layer)
            ly = y - 1
            pos[node.left.id] = (lx, ly)
            q.append((node.left, lx, ly, layer + 1))

        if node.right is not None:
            g.add_edge(node.id, node.right.id)
            rx = x + 1 / (2 ** layer)
            ry = y - 1
            pos[node.right.id] = (rx, ry)
            q.append((node.right, rx, ry, layer + 1))

    return g, pos, labels


def dfs_order_iter(root: Node):
    if root is None:
        return []

    order = []
    stack = [root]

    while stack:
        node = stack.pop()
        order.append(node.id)

        # Щоб лівий був першим: додаємо right, потім left
        if node.right is not None:
            stack.append(node.right)
        if node.left is not None:
            stack.append(node.left)

    return order


def bfs_order_iter(root: Node):
    if root is None:
        return []

    order = []
    q = deque([root])

    while q:
        node = q.popleft()
        order.append(node.id)

        if node.left is not None:
            q.append(node.left)
        if node.right is not None:
            q.append(node.right)

    return order


def visualize_traversal(root: Node, order_ids, title: str, pause_s: float = 0.8):
    if root is None:
        return

    total_nodes = count_nodes_iter(root)
    if len(order_ids) != total_nodes:
        raise ValueError(
            f"Помилка: порядок обходу містить {len(order_ids)} вузлів, а в дереві {total_nodes}."
        )

    g, pos, labels = build_graph_pos_labels_iter(root)
    total_steps = len(order_ids)

    colors = {}

    plt.ion()
    fig, ax = plt.subplots(figsize=(9, 5))
    fig.canvas.manager.set_window_title(title)

    default_unvisited = f"#{DARK_RGB[0]:02x}{DARK_RGB[1]:02x}{DARK_RGB[2]:02x}"

    for step, node_id in enumerate(order_ids):
        colors[node_id] = generate_color(step, total_steps)

        ax.clear()
        ax.set_title(f"{title} — крок {step + 1}/{total_steps}")
        ax.axis("off")

        node_colors = [colors.get(n, default_unvisited) for n in g.nodes()]
        nx.draw(
            g,
            pos=pos,
            labels={nid: str(labels[nid]) for nid in labels},
            arrows=False,
            node_size=2500,
            node_color=node_colors,
            ax=ax,
        )

        plt.pause(pause_s)

    plt.ioff()
    plt.show()


if __name__ == "__main__":
    heap_list = [1, 3, 5, 7, 9, 2, 4, 34, 2, 1, 2]
    heapq.heapify(heap_list)

    root = build_heap_tree_iter(heap_list)

    dfs_ids = dfs_order_iter(root)
    visualize_traversal(root, dfs_ids, title="DFS (обхід у глибину)", pause_s=0.8)

    bfs_ids = bfs_order_iter(root)
    visualize_traversal(root, bfs_ids, title="BFS (обхід у ширину)", pause_s=0.8)
