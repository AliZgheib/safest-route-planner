"""A* search for shortest and risk-adjusted routes on the street graph."""

import heapq
import math
from itertools import count
from time import perf_counter
from typing import Literal, Mapping, Sequence, TypedDict

from app.graph.mock_graph import NODES, STREETS

Objective = Literal["shortest", "safest"]
RISK_WEIGHT = 1.0


class RouteMetrics(TypedDict):
    nodes_examined: int
    route_length: float
    route_risk: float
    run_time_ms: float


class AStarResult(TypedDict):
    visited: list[str]
    path: list[str]
    cost: float
    metrics: RouteMetrics


def a_star(
    start: str,
    goal: str,
    objective: Objective = "safest",
    nodes: Mapping[str, tuple[float, float]] = NODES,
    streets: Sequence[tuple[str, str, float]] = STREETS,
) -> AStarResult:
    """Find an optimal route; average risk is reported, not optimized directly."""
    if start not in nodes or goal not in nodes:
        raise ValueError(f"Unknown start or goal: {start!r}, {goal!r}")
    if objective not in ("shortest", "safest"):
        raise ValueError(f"Unsupported objective: {objective!r}")

    adjacency: dict[str, list[tuple[str, float, float]]] = {
        node: [] for node in nodes
    }
    edge_data: dict[tuple[str, str], tuple[float, float]] = {}
    for first, second, risk in streets:
        if first not in nodes or second not in nodes:
            raise ValueError(f"Street references an unknown node: {first!r}, {second!r}")
        if not 0 <= risk <= 1:
            raise ValueError(f"Street risk must be normalized to [0, 1]: {risk!r}")

        length = math.dist(nodes[first], nodes[second])
        adjacency[first].append((second, length, risk))
        adjacency[second].append((first, length, risk))
        edge_data[(first, second)] = (length, risk)
        edge_data[(second, first)] = (length, risk)

    def heuristic(node: str) -> float:
        return math.dist(nodes[node], nodes[goal])

    def edge_cost(length: float, risk: float) -> float:
        if objective == "shortest":
            return length
        return length * (1 + RISK_WEIGHT * risk)

    started_at = perf_counter()
    sequence = count()
    frontier = [(heuristic(start), next(sequence), 0.0, start)]
    best_cost = {start: 0.0}
    parents: dict[str, str] = {}
    visited: list[str] = []

    while frontier:
        _, _, queued_cost, current = heapq.heappop(frontier)
        if queued_cost > best_cost[current]:
            continue

        visited.append(current)
        if current == goal:
            path = [goal]
            while path[-1] != start:
                path.append(parents[path[-1]])
            path.reverse()

            path_edges = [edge_data[(a, b)] for a, b in zip(path, path[1:])]
            route_length = sum(length for length, _ in path_edges)
            route_risk = (
                sum(risk for _, risk in path_edges) / len(path_edges)
                if path_edges
                else 0.0
            )
            elapsed_ms = (perf_counter() - started_at) * 1000
            return {
                "visited": visited,
                "path": path,
                "cost": queued_cost,
                "metrics": {
                    "nodes_examined": len(visited),
                    "route_length": round(route_length, 3),
                    "route_risk": round(route_risk, 3),
                    "run_time_ms": round(elapsed_ms, 3),
                },
            }

        for neighbor, length, risk in adjacency[current]:
            candidate_cost = queued_cost + edge_cost(length, risk)
            if candidate_cost >= best_cost.get(neighbor, math.inf):
                continue
            best_cost[neighbor] = candidate_cost
            parents[neighbor] = current
            priority = candidate_cost + heuristic(neighbor)
            heapq.heappush(
                frontier,
                (priority, next(sequence), candidate_cost, neighbor),
            )

    raise ValueError(f"No route found from {start!r} to {goal!r}")
