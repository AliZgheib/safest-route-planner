"""MOCK algorithm results. Nothing here is computed by a real search.

Each entry is a canned answer: the order the algorithm "visited" intersections, and the route
it "found". The route length and risk are measured on the mock map, so they are consistent
with it. Replace this file with the real Dijkstra when it is written. To add another
algorithm later (for example A*), add its entries here and its name in `api/routes.py`.
"""

from app.graph.mock_graph import GOAL, START, street_length, street_risk

SHORTEST_PATH = ["d0", "c0", "b0", "b1", "b2", "a2", "a3", "a4"]
SAFEST_PATH = ["d0", "d1", "d2", "d3", "d4", "c4", "b4", "a4"]

# (algorithm, objective) -> (visited order, path)
MOCK_RUNS: dict[tuple[str, str], tuple[list[str], list[str]]] = {
    ("dijkstra", "shortest"): (
        ["d0", "c0", "d1", "b0", "c1", "d2", "a0", "b1", "c2", "d3", "a1", "b2",
         "c3", "d4", "a2", "b3", "c4", "a3", "b4", "a4"],
        SHORTEST_PATH,
    ),
    ("dijkstra", "safest"): (
        ["d0", "d1", "c0", "d2", "c1", "d3", "c2", "d4", "b0", "c3", "c4", "b1",
         "b4", "b2", "a4"],
        SAFEST_PATH,
    ),
}


def mock_run(algorithm: str, objective: str) -> dict:
    visited, path = MOCK_RUNS[(algorithm, objective)]
    pairs = list(zip(path, path[1:]))
    length = sum(street_length(a, b) for a, b in pairs)
    risk = sum(street_risk(a, b) for a, b in pairs) / len(pairs)
    return {
        "mock": True,
        "algorithm": algorithm,
        "objective": objective,
        "start": START,
        "goal": GOAL,
        "visited": visited,
        "path": path,
        "metrics": {
            "nodes_examined": len(visited),
            "route_length": round(length, 3),
            "route_risk": round(risk, 3),
            "run_time_ms": None,  # no real run, so no real time
        },
    }
