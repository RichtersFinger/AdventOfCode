"""Advent of Code 2026 - Day 6: Obscured Airfield, Part 2"""

import sys

import one


def graph_to_grid(graph: dict[str, one.Node]) -> list[list[str]]:
    """Assumes a graph that can be arranged in a planar grid with odd
    edge-length and bidirectional connections between axis-aligned neighbors.
    Returns center node.

    Sweeps for distance starting in corner nodes. Then arbitrarily anchors and
    orients grid in the plane by selecting corner nodes as well as defining
    bottom left at grid position (0,0).
    Calculates grid positions based on sweep distance and intersections of
    iso-lines.
    """

    corners = [n for n in graph.values() if len(n.neighbors) == 2]
    distance_by_node_by_corner = {
        corner.id_: one.sweep_for_distance(graph, corner) for corner in corners
    }

    # assign grid orientation based on corner distance relative to bl
    bl, br, tl, _ = map(
        lambda x: x[0],
        sorted(
            [
                (
                    corner,
                    distance_by_node_by_corner[corners[0].id_][corner.id_],
                )
                for corner in corners
            ],
            key=lambda x: x[1],
        ),
    )

    grid: list[list[str]] = [
        [None for _ in range(distance_by_node_by_corner[bl.id_][br.id_] + 1)]
        for _ in range(distance_by_node_by_corner[bl.id_][tl.id_] + 1)
    ]

    # calculate iso-line intersections:
    # bl iso-lines: y = -x + delta_bl
    # br iso-lines: y = x + delta_br - delta_bl_br
    # intersection:
    # x = (delta_bl - delta_br + delta_bl_br)/2
    # y = (delta_bl + delta_br - delta_bl_br)/2
    delta_bl_br = distance_by_node_by_corner[bl.id_][br.id_]
    for node in graph.values():
        x = (
            distance_by_node_by_corner[bl.id_][node.id_]
            - distance_by_node_by_corner[br.id_][node.id_]
            + delta_bl_br
        ) // 2
        y = (
            distance_by_node_by_corner[bl.id_][node.id_]
            + distance_by_node_by_corner[br.id_][node.id_]
            - delta_bl_br
        ) // 2
        grid[y][x] = node.id_

    return grid


def find_2026(grid: list[list[str]]) -> tuple[int, int]:
    """Checks which orientation and parity satisfies the required
    conditions."""

    if sys.argv[1].endswith(".test"):
        target_1 = 11, 20
        target_2 = 10, 22
        target_3 = 12, 20
        target_id = "7"
    else:
        target_1 = 47, 30
        target_2 = 29, 59
        target_3 = 56, 35
        target_id = "2026"

    grid_ = list(list(row) for row in grid)
    for _ in [1, -1]:
        for _ in [0, 90, 180, 270]:
            node_1 = next(
                (
                    (x, y)
                    for y, row in enumerate(grid_)
                    for x, id_ in enumerate(row)
                    if id_ == "1"
                )
            )
            node_2 = next(
                (
                    (x, y)
                    for y, row in enumerate(grid_)
                    for x, id_ in enumerate(row)
                    if id_ == "2"
                )
            )
            node_3 = next(
                (
                    (x, y)
                    for y, row in enumerate(grid_)
                    for x, id_ in enumerate(row)
                    if id_ == "3"
                )
            )

            offset = target_1[0] - node_1[0], target_1[1] - node_1[1]

            if (
                node_2[0] + offset[0] == target_2[0]
                and node_2[1] + offset[1] == target_2[1]
                and node_3[0] + offset[0] == target_3[0]
                and node_3[1] + offset[1] == target_3[1]
            ):
                return next(
                    (
                        (x + offset[0], y + offset[1])
                        for y, row in enumerate(grid_)
                        for x, id_ in enumerate(row)
                        if id_ == target_id
                    )
                )

            # change orientation
            rotated = [[0] * len(grid_) for _ in range(len(grid_[0]))]
            for ri, row in enumerate(grid_):
                for ci, col in enumerate(row):
                    rotated[len(grid_[0]) - 1 - ci][ri] = col
            grid_ = rotated

        # mirror
        grid_ = list(reversed(grid_))


if __name__ == "__main__":
    print(find_2026(graph_to_grid(one.build_graph())))
