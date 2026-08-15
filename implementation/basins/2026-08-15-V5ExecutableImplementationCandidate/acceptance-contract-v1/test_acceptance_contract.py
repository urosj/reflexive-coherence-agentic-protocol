#!/usr/bin/env python3
"""Self-check the frozen candidate-v3 acceptance oracle before implementation."""

from __future__ import annotations

import hashlib
import json
import re
import unittest
from pathlib import Path
from typing import Any


HERE = Path(__file__).resolve().parent
BASIN = HERE.parent
REPO = BASIN.parents[2]
CONTRACT_PATH = HERE / "candidate-v3-acceptance.json"

EXPECTED_EVENTS = {
    "question_asked",
    "human_response",
    "light_step_completed",
    "handoff_offered",
    "receiver_accepted",
    "receiver_refused_or_incomplete",
    "execution_started",
    "escalation_started",
    "escalation_resolved",
    "preserved_state_changed",
    "explicit_reopen",
    "redirected",
    "hidden_context_detected",
    "pressure_detected",
    "user_closed",
}

EXPECTED_STATE_CLASSES = {
    "closed",
    "pending_handoff",
    "pending_escalation",
    "ordinary_preserve",
    "ask_ready",
    "light_ready",
    "handoff_ready",
    "execution_ready",
    "escalation_ready",
}

EXPECTED_REQUIREMENTS = {
    "A-RECORD-FLOOR",
    "A-SOURCE-STATE-AUTHORIZATION",
    "A-CANDIDATE-HANDOFF-INGRESS",
    "A-CANDIDATE-ESCALATION-INGRESS",
    "A-PENDING-OWNER-INVARIANT",
    "A-HANDOFF-PHASE-EVIDENCE",
    "A-AUTHORITY-DISPOSITION",
    "A-QUESTION-CONSUMPTION",
    "A-LIGHT-STEP-CONSUMPTION",
    "A-HANDOFF-POSTCONDITIONS",
    "A-ESCALATION-POSTCONDITIONS",
    "A-PRESERVATION-CHANGE",
    "A-CLOSURE-REOPEN-REDIRECT",
    "A-PRIORITY-POSTCONDITIONS",
    "A-EXECUTION-TERMINAL",
    "A-NO-IDEMPOTENT-ADVANCE",
    "A-REJECTION-AUTHORITY",
    "A-STRICT-JSON",
    "A-RESULT-CLAIMS",
    "A-CONTRACT-SHAPE",
    "A-REQUIREMENT-TRACE",
    "A-JUDGMENT-BOUNDARY",
}


def load_contract() -> dict[str, Any]:
    payload = json.loads(CONTRACT_PATH.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise AssertionError("acceptance contract root must be an object")
    return payload


def heading_anchors(markdown: str) -> set[str]:
    anchors: set[str] = set()
    for line in markdown.splitlines():
        if not re.match(r"^#{1,6} +", line):
            continue
        heading = re.sub(r"^#{1,6} +", "", line).strip().lower()
        heading = re.sub(r"[^a-z0-9 _-]", "", heading)
        anchors.add(re.sub(r"[ _]+", "-", heading))
    return anchors


class AcceptanceContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.contract = load_contract()

    def test_identity_and_freeze_intent_are_explicit(self) -> None:
        self.assertEqual(
            self.contract["contract_id"],
            "v5-executable-candidate-v3-acceptance-39927d6-v1",
        )
        self.assertTrue(self.contract["frozen_before_candidate_v3"])
        self.assertIn("frozen", self.contract["contract_version"])

    def test_normative_hashes_match(self) -> None:
        source = self.contract["normative_oracle"]
        base = REPO / source["base_path"]
        self.assertEqual(set(source["sha256"]), {path.name for path in base.iterdir() if path.is_file()})
        for filename, expected in source["sha256"].items():
            actual = hashlib.sha256((base / filename).read_bytes()).hexdigest()
            self.assertEqual(actual, expected, filename)

    def test_event_and_source_state_totality(self) -> None:
        events = self.contract["events"]
        self.assertEqual(set(events), EXPECTED_EVENTS)
        self.assertEqual(len(events), len(set(events)))

        classes = self.contract["source_state_classes_in_precedence_order"]
        ids = [entry["id"] for entry in classes]
        self.assertEqual(set(ids), EXPECTED_STATE_CLASSES)
        self.assertEqual(len(ids), len(set(ids)))
        for entry in classes:
            self.assertTrue(entry["predicate"])
            self.assertTrue(entry["authorized_events"])
            self.assertLessEqual(set(entry["authorized_events"]), EXPECTED_EVENTS)

    def test_requirement_ids_are_closed_and_unique(self) -> None:
        requirements = self.contract["requirements"]
        ids = [entry["id"] for entry in requirements]
        self.assertEqual(set(ids), EXPECTED_REQUIREMENTS)
        self.assertEqual(len(ids), len(set(ids)))
        for entry in requirements:
            self.assertTrue(entry["authority"])
            self.assertTrue(entry["sources"])
            self.assertTrue(entry["rule"])

    def test_every_source_and_anchor_resolves(self) -> None:
        normative_base = REPO / self.contract["normative_oracle"]["base_path"]
        for requirement in self.contract["requirements"]:
            for source in requirement["sources"]:
                path_text, separator, anchor = source.partition("#")
                path = normative_base / path_text
                if not path.exists():
                    path = BASIN / path_text
                self.assertTrue(path.is_file(), f"missing source {source}")
                if separator:
                    anchors = heading_anchors(path.read_text(encoding="utf-8"))
                    self.assertIn(anchor, anchors, source)

    def test_every_blocker_maps_to_a_frozen_requirement(self) -> None:
        dispositions = self.contract["residual_disposition"]
        blocking = [item for item in dispositions if item["disposition"] == "blocking"]
        self.assertTrue(blocking)
        for item in blocking:
            self.assertTrue(item["requirement_ids"])
            self.assertLessEqual(set(item["requirement_ids"]), EXPECTED_REQUIREMENTS)

        overreach = [item for item in dispositions if item["disposition"] == "rejected-as-overreach"]
        self.assertTrue(overreach)
        for item in overreach:
            self.assertNotIn("requirement_ids", item)

    def test_gate_prevents_silent_scope_widening(self) -> None:
        admission = self.contract["admission_rule"]
        self.assertIn("closure_oracle_defect", admission["new_normative_requirement_rule"])
        self.assertIn("closure_oracle_reopen_required", admission["verdicts"])
        reviewer_rules = " ".join(self.contract["acceptance_gate"]["reviewer_must"])
        self.assertIn("violated requirement id", reviewer_rules)
        self.assertIn("silently adding", reviewer_rules)

    def test_required_test_families_cover_both_transition_sides(self) -> None:
        families = " ".join(self.contract["required_test_families"])
        for phrase in (
            "source-state by event",
            "candidate-side pending-handoff",
            "handoff phase-field",
            "contract-shape mutation",
            "universal rejection authority",
            "repository implementation regressions",
        ):
            self.assertIn(phrase, families)


if __name__ == "__main__":
    unittest.main(verbosity=2)
