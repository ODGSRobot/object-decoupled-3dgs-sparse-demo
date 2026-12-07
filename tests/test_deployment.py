import unittest

import pandas as pd

from odgs_sparse_demo.metrics import DEPLOYMENT_TASKS, deployment_summary


class DeploymentTests(unittest.TestCase):
    def setUp(self):
        # An artificial, deliberately unbalanced batch.
        self.df = pd.DataFrame(
            {"task": task, "method": "Ours", "seed": s, "trial_id": j, "success": int(i == 0)}
            for i, task in enumerate(DEPLOYMENT_TASKS.values())
            for s in (1, 2)
            for j in range(3 if i == 0 else 1)
        )

    def test_two_weights_on_same_trials(self):
        stats = deployment_summary(self.df)
        self.assertEqual(stats["pooled"]["trials"], 12)
        self.assertEqual(stats["pooled"]["rate_pct"], 50.0)
        self.assertEqual(stats["equal_weight_rate_pct"], 25.0)
        self.assertEqual(stats["task_seed_groups"], 8)
        self.assertIn("box/cabinet opening", stats["tasks"])

    def test_invalid_batches(self):
        for field, value in [("method", "other"), ("task", "other"), ("success", 2)]:
            bad = self.df.copy()
            bad.loc[0, field] = value
            with self.assertRaises(ValueError):
                deployment_summary(bad)
        for bad in [pd.concat([self.df, self.df.head(1)]), self.df.iloc[:-1]]:
            with self.assertRaises(ValueError):
                deployment_summary(bad)
