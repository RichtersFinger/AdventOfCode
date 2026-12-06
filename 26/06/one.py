"""Advent of Code 2026 - Day 6: Obscured Airfield, Part 1"""

import sys
from pathlib import Path
from dataclasses import dataclass, field


@dataclass
class Node:
    id_: str
    neighbors: list[str] = field(default_factory=list)


def build_graph() -> dict[str, Node]:
    """Returns mapping of graph nodes."""
    nodes = {}
    for line in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines():
        id_, neighbors = line.split("-")
        if id_ not in nodes:
            nodes[id_] = Node(id_)

        for neighbor in neighbors.split(","):
            if neighbor not in nodes:
                nodes[neighbor] = Node(neighbor)
            nodes[id_].neighbors.append(neighbor)
            nodes[neighbor].neighbors.append(id_)

    return nodes


def sweep_for_distance(
    graph: dict[str, Node], node: Node, distances: dict[str, int] | None = None
) -> dict[str, int]:
    """Recursively calculates distance in graph starting on node and tracking
    in distances."""
    if distances is None:
        distances = {node.id_: 0}
    for neighbor in map(graph.get, node.neighbors):
        if (
            neighbor.id_ in distances
            and distances[neighbor.id_] <= distances[node.id_] + 1
        ):
            continue
        distances[neighbor.id_] = distances[node.id_] + 1
        sweep_for_distance(graph, neighbor, distances)

    return distances


def find_center(graph: dict[str, Node]) -> Node:
    """Assumes a graph that can be arranged in a planar grid with odd
    edge-length and bidirectional connections between axis-aligned neighbors.
    Returns center node.

    Sweeps for distance starting in corner nodes and finds node with same
    distance from all corners (i.e., the center).
    """

    corners = [n for n in graph.values() if len(n.neighbors) == 2]
    distance_by_node_by_corner = {
        corner.id_: sweep_for_distance(graph, corner) for corner in corners
    }

    for node in graph.values():
        if (
            len(
                set(
                    distance_by_node_by_corner[corner.id_][node.id_]
                    for corner in corners
                )
            )
            == 1
        ):
            return node


if __name__ == "__main__":
    print(find_center(build_graph()))
