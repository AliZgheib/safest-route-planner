import math
import unittest

from app.algorithms.astar import RISK_WEIGHT, a_star


class AStarTests(unittest.TestCase):
    def setUp(self) -> None:
        self.nodes = {
            "start": (0.0, 0.0),
            "goal": (2.0, 0.0),
            "middle": (1.0, 1.0),
        }
        self.streets = [
            ("start", "goal", 0.9),
            ("start", "middle", 0.1),
            ("middle", "goal", 0.1),
        ]

    def test_shortest_objective_chooses_shorter_risky_edge(self) -> None:
        result = a_star("start", "goal", "shortest", self.nodes, self.streets)

        self.assertEqual(result["path"], ["start", "goal"])
        self.assertEqual(result["cost"], 2.0)
        self.assertEqual(result["metrics"]["route_risk"], 0.9)

    def test_safest_objective_uses_weighted_distance_and_reports_average_risk(self) -> None:
        result = a_star("start", "goal", "safest", self.nodes, self.streets)

        self.assertEqual(result["path"], ["start", "middle", "goal"])
        self.assertAlmostEqual(
            result["cost"],
            math.sqrt(2) * 2 * (1 + RISK_WEIGHT * 0.1),
        )
        self.assertEqual(result["metrics"]["route_risk"], 0.1)

    def test_start_equal_to_goal_returns_zero_length_path(self) -> None:
        result = a_star("start", "start", nodes=self.nodes, streets=[])

        self.assertEqual(result["path"], ["start"])
        self.assertEqual(result["metrics"]["route_length"], 0.0)
        self.assertEqual(result["metrics"]["route_risk"], 0.0)

    def test_rejects_risk_outside_normalized_range(self) -> None:
        with self.assertRaisesRegex(ValueError, "normalized to \\[0, 1\\]"):
            a_star(
                "start",
                "goal",
                nodes=self.nodes,
                streets=[("start", "goal", 1.1)],
            )

    def test_reports_unreachable_goal(self) -> None:
        with self.assertRaisesRegex(ValueError, "No route found"):
            a_star(
                "start",
                "goal",
                nodes=self.nodes,
                streets=[("start", "middle", 0.1)],
            )


if __name__ == "__main__":
    unittest.main()
