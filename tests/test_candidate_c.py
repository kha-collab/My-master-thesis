"""Candidate C scientific regression checks / Candidate C 科學計算回歸測試。"""

import csv
import json
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path
from unittest.mock import patch

import matplotlib
matplotlib.use("Agg")
import numpy as np
import pandas as pd

from src.candidate_c import evaluate as ev
from src.candidate_c import validation_parity as parity
from src.candidate_c.metrics import metric_vector
from src.candidate_c.renderer import LEAD_COLORS, LEAD_NAMES, luminance_rgb, render_candidate_c

ROOT = Path(__file__).resolve().parents[1]


class RenderingTests(unittest.TestCase):
    def test_protocol_digest_and_arm_summaries(self):
        path = next((ROOT / "configs").glob("*protocol_locked*.json"))
        self.assertEqual(ev.sha256(path), "bf629637fa91aa60e56f3d91f907936ae42dd9aa477c332edac3cab7efc913d8")
        protocol = json.loads(path.read_bytes())
        self.assertEqual(protocol["planned_final_comparison"]["primary_metric"], "macro AUROC")
        self.assertEqual(protocol["renderer"]["lead_order"], LEAD_NAMES)
        self.assertEqual([protocol["renderer"]["color_by_lead"][k] for k in LEAD_NAMES], LEAD_COLORS)
        with (ROOT / "results/candidate_c/training_evidence.csv").open() as handle:
            arms = list(csv.DictReader(handle))
        self.assertEqual({r["arm_id"] for r in arms}, set(ev.ARM_IDS))
        for r in arms:
            self.assertEqual(r["protocol_sha256"], ev.sha256(path))
            self.assertEqual(r["split_manifest_sha256"], ev.SPLIT_SHA)
            self.assertEqual((r["best_epoch"], r["epochs_completed"]), ("3", "10"))

    def test_luminance_matches_all_three_planes(self):
        wave = np.random.default_rng(7).normal(size=(2500, 12)).astype(np.float32)
        rgb = render_candidate_c(wave)
        self.assertEqual(rgb.size, (512, 384))
        self.assertEqual(rgb.mode, "RGB")
        self.assertTrue(np.any(np.asarray(rgb)[:, :, 0] != np.asarray(rgb)[:, :, 1]))
        gray = np.asarray(luminance_rgb(rgb))
        for j in range(3):
            np.testing.assert_array_equal(gray[:, :, j], np.asarray(rgb.convert("L")))

    def test_invalid_or_flat_render_rejected(self):
        for wave in (np.zeros((12, 2500)), np.full((2500, 12), np.nan), np.ones((2500, 12))):
            with self.subTest(shape=wave.shape), self.assertRaises(ValueError):
                render_candidate_c(wave)


class ScoringTests(unittest.TestCase):
    def test_weighted_metrics_match_duplicated_ecgs(self):
        y, p, _, _ = ev.synthetic_example()
        weights = np.resize([2, 0, 3, 1], len(y))
        weights = np.asarray(weights)
        weighted = metric_vector(y, p, weights)
        expanded = np.repeat(np.arange(len(y)), weights)
        repeated = metric_vector(y[expanded], p[expanded])
        for metric in ev.METRICS:
            np.testing.assert_allclose(weighted[metric], repeated[metric], atol=1e-14)

    def test_macro_ci_uses_within_draw_means_and_patient_pairing(self):
        y, c, g, patients = ev.synthetic_example()
        draws = 14
        rows = list(ev.paired_results(y, c, g, patients, draws=draws, seed=51))
        self.assertEqual(len(rows), 24)
        rng = np.random.default_rng(51)
        unique = np.unique(patients)
        expected = []
        for _ in range(draws):
            sampled = rng.choice(unique, size=len(unique), replace=True)
            idx = np.concatenate([np.flatnonzero(patients == p) for p in sampled])
            color, gray = metric_vector(y[idx], c[idx]), metric_vector(y[idx], g[idx])
            if color is not None:
                expected.append([np.mean(gray[m] - color[m]) for m in ev.METRICS])
        for j, row in enumerate(r for r in rows if r["target"] == "MACRO"):
            self.assertEqual(row["metric"], ev.METRICS[j])
            self.assertEqual(row["valid_bootstrap_draws"], len(expected))
            np.testing.assert_allclose([row["ci95_low"], row["ci95_high"]],
                                       np.percentile(np.array(expected)[:, j], [2.5, 97.5]), atol=1e-14)
            self.assertAlmostEqual(row["gray_minus_color"], row["luminance_gray"] - row["color"])

    def test_degenerate_draws_are_dropped_for_every_label(self):
        y = np.tile([[0], [1]], (1, 5))
        p = .1 + .8 * y
        rows = list(ev.paired_results(y, p, p, np.array([4, 8]), draws=15, seed=2))
        counts = {r["valid_bootstrap_draws"] for r in rows}
        self.assertEqual(len(counts), 1)
        self.assertTrue(0 < counts.pop() < 15)
        self.assertTrue(all((r["gray_minus_color"], r["ci95_low"], r["ci95_high"]) == (0, 0, 0)
                            for r in rows))

    def test_identifiers_finiteness_and_alignment(self):
        meta = pd.DataFrame({"ecg_id": [22, 11], "target_row": [7, 9]})
        pred = meta.assign(**{k: [.2, .8] for k in ev.PROB})
        valid = ev.aligned_probabilities(pred.iloc[::-1], meta)
        np.testing.assert_array_equal(valid[:, 0], np.array([.2, .8]))
        for bad in [pred.iloc[:1], pred.assign(target_row=[7, 7]), pred.assign(target_row=[9, 7]),
                    pred.assign(prob_MI=[np.nan, .9]), pred.assign(prob_MI=[1.2, .9])]:
            with self.assertRaises(ValueError):
                ev.aligned_probabilities(bad, meta)

    def test_archive_reader_with_fabricated_exports(self):
        n = sum(ev.SPLIT_COUNTS.values())
        ids = np.arange(n)
        test_start = n - ev.SPLIT_COUNTS["test"]
        splits = np.repeat(list(ev.SPLIT_COUNTS), list(ev.SPLIT_COUNTS.values()))
        pids = ids.copy()
        pids[test_start:] = test_start + np.arange(n - test_start) % 1877
        frame = pd.DataFrame({"ecg_id": ids, "target_row": 2 * ids, "patient_id": pids, "split": splits})
        for j, label in enumerate(ev.TARGETS):
            frame[label] = np.where(ids >= test_start, ((ids + j) % 2).astype(str), "unused")
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            split = folder / "split.csv"
            frame.to_csv(split, index=False)
            pred = frame.loc[test_start:, ev.KEYS].copy()
            arms, paths = [], []
            for j, arm in enumerate(ev.ARM_IDS):
                path = folder / f"arm{j}.csv"
                pred.assign(**{k: .2 + .4 * j for k in ev.PROB}).iloc[::-1].to_csv(path, index=False)
                arms.append({"arm_id": arm, "predictions_sha256": ev.sha256(path)})
                paths.append(path)
            manifest = folder / "evaluation.json"
            digest = ev.sha256(split)
            manifest.write_text(json.dumps({"status": "complete", "split_manifest_sha256": digest,
                                            "test_label_columns": list(ev.TARGETS), "arms": arms}))
            with patch.object(ev, "SPLIT_SHA", digest):
                y, color, gray, patients = ev.read_historical(split, manifest, *paths)
                self.assertEqual(y.shape, (2158, 5))
                self.assertEqual(len(np.unique(patients)), 1877)
                np.testing.assert_array_equal(y[:, 1], (ids[test_start:] + 1) % 2)
                self.assertTrue((gray > color).all())
                with self.assertRaisesRegex(ValueError, "Prediction SHA-256"):
                    ev.read_historical(split, manifest, *paths[::-1])
            with self.assertRaisesRegex(ValueError, "Frozen split"):
                ev.read_historical(split, manifest, *paths)

    def test_validation_parity_preserves_keys_and_tolerance(self):
        idx = np.arange(2147)
        meta = pd.DataFrame({"ecg_id": idx + 10, "target_row": idx,
                             "split": ["validation"] * 2146 + ["test"]})
        pred = meta.loc[:2145, ev.KEYS].assign(**{k: .5 for k in ev.PROB})
        protocol = next((ROOT / "configs").glob("*protocol_locked*.json"))
        registry = pd.read_csv(ROOT / "docs/model_registry.csv").set_index("model_id")
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            args = Namespace(split=folder/"split.csv", validation_manifest=folder/"manifest.json",
                             reference=folder/"reference.csv", reproduced=folder/"fresh.csv",
                             subset=folder/"subset.csv", arm="color", atol=.01)
            meta.to_csv(args.split, index=False)
            pred.to_csv(args.reference, index=False)
            keys = pred.loc[[3, 0, 2], ev.KEYS]
            keys.to_csv(args.subset, index=False)
            fresh = pred.loc[[0, 2, 3]].copy()
            fresh.to_csv(args.reproduced, index=False)
            records = [{"arm_id": a, "test_evaluation_performed": False, "probability_columns": ev.PROB,
                        "predictions_sha256": ev.sha256(args.reference),
                        "checkpoint_sha256": registry.at[a, "checkpoint_sha256"]} for a in ev.ARM_IDS]
            args.validation_manifest.write_text(json.dumps({"test_evaluation_performed": False,
                "protocol_sha256": ev.sha256(protocol), "split_manifest_sha256": ev.sha256(args.split),
                "arms": records}))
            with patch.object(parity, "SPLIT_SHA", ev.sha256(args.split)):
                result = parity.compare(args)
                self.assertTrue(result["all_within_tolerance"])
                self.assertEqual(result["validation_ecgs"], 3)
                fresh.loc[2, "prob_NORM"] += .02
                fresh.to_csv(args.reproduced, index=False)
                result = parity.compare(args)
                self.assertFalse(result["all_within_tolerance"])
                self.assertEqual(result["values_above_tolerance"]["NORM"], 1)
                meta.loc[[2146], ev.KEYS].to_csv(args.subset, index=False)
                with self.assertRaisesRegex(ValueError, "Subset"):
                    parity.compare(args)

    def test_reported_grid_and_rounding(self):
        rows = pd.read_csv(ROOT / "results/candidate_c/fold10_reported_4dp.csv").to_dict("records")
        ev.check_reported(rows)
        self.assertEqual(len(rows), 24)
        rows[0]["ci95_low"] += .00004
        ev.check_reported(rows)
        rows[0]["ci95_low"] += .00002
        with self.assertRaisesRegex(ValueError, "Rounded reference"):
            ev.check_reported(rows)
        with self.assertRaisesRegex(ValueError, "Incomplete"):
            ev.check_reported(rows[:-1])


if __name__ == "__main__":
    unittest.main()
