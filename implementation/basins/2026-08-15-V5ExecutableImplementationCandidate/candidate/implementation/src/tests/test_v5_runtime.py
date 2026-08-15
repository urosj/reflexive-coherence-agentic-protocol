import copy
import hashlib
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


TEST_DIR = Path(__file__).resolve().parent
SRC_DIR = TEST_DIR.parent
RUNTIME_PATH = SRC_DIR / "v5_runtime.py"
CONTRACT_PATH = SRC_DIR / "v5_contract.json"
FIXTURE_PATH = TEST_DIR / "fixtures" / "v5_records.json"


def _load_runtime_module():
    spec = importlib.util.spec_from_file_location("candidate_v5_runtime", RUNTIME_PATH)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _repo_root() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / ".git").exists():
            return parent
    raise AssertionError("repository root not found")


class V5RuntimeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.module = _load_runtime_module()
        cls.contract = cls.module.load_contract(CONTRACT_PATH)
        cls.runtime = cls.module.V5Runtime(cls.contract)
        cls.records = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))["records"]

    def record(self, name: str) -> dict:
        return copy.deepcopy(self.records[name])

    @staticmethod
    def base_record(route: str, action: str, owner: str) -> dict:
        return {
            "mode": "test",
            "claim_ceiling": "bounded test claim",
            "state_summary": "synthetic compatibility check",
            "execution_route": route,
            "next_allowed_action": action,
            "action_owner": owner,
        }

    def test_contract_matches_accepted_fingerprint_closed_values(self) -> None:
        repo_root = _repo_root()
        source = self.contract["source"]
        fingerprint = json.loads(
            (repo_root / source["base_path"] / "protocol-fingerprint.json").read_text(encoding="utf-8")
        )
        self.assertEqual(self.contract["routes"], fingerprint["closed_route_enum"])
        self.assertEqual(self.contract["actions"], fingerprint["closed_next_allowed_action_enum"])
        self.assertEqual(self.contract["owners"], fingerprint["closed_action_owner_enum"])
        self.assertEqual(self.contract["required_fields"], fingerprint["global_record_floor"])
        self.assertEqual(
            self.contract["triggered_fields"],
            fingerprint["triggered_field_contract"]["allowed_fields"],
        )
        self.assertEqual(
            self.contract["route_action_compatibility"],
            fingerprint["route_action_compatibility"],
        )
        self.assertEqual(
            self.contract["action_owner_compatibility"],
            fingerprint["action_owner_compatibility"],
        )

    def test_all_frozen_source_hashes_match(self) -> None:
        repo_root = _repo_root()
        source = self.contract["source"]
        for filename, expected in source["sha256"].items():
            payload = (repo_root / source["base_path"] / filename).read_bytes()
            self.assertEqual(hashlib.sha256(payload).hexdigest(), expected, filename)

    def test_all_27_accepted_example_records_conform(self) -> None:
        self.assertEqual(len(self.records), 27)
        failures = {
            name: self.runtime.validate_record(record).to_dict()
            for name, record in self.records.items()
            if not self.runtime.validate_record(record).valid
        }
        self.assertEqual(failures, {})

    def test_every_declared_route_action_pair_conforms(self) -> None:
        for route, actions in self.contract["route_action_compatibility"].items():
            for action in actions:
                owner = self.contract["action_owner_compatibility"][action][0]
                with self.subTest(route=route, action=action, owner=owner):
                    result = self.runtime.validate_record(self.base_record(route, action, owner))
                    self.assertTrue(result.valid, result.to_dict())

    def test_every_declared_action_owner_pair_conforms(self) -> None:
        for action, owners in self.contract["action_owner_compatibility"].items():
            route = next(
                route
                for route, actions in self.contract["route_action_compatibility"].items()
                if action in actions
            )
            for owner in owners:
                with self.subTest(route=route, action=action, owner=owner):
                    result = self.runtime.validate_record(self.base_record(route, action, owner))
                    self.assertTrue(result.valid, result.to_dict())

    def test_each_triggered_field_accepts_a_non_empty_string(self) -> None:
        base = self.record("record_floor_pre_question")
        for field in self.contract["triggered_fields"]:
            candidate = copy.deepcopy(base)
            candidate[field] = "quick_contact" if field == "foreground_axis" else "visible value"
            with self.subTest(field=field):
                self.assertTrue(self.runtime.validate_record(candidate).valid)

    def test_each_triggered_field_rejects_wrong_types_without_coercion(self) -> None:
        base = self.record("record_floor_pre_question")
        for bad_value in ([], {}, 0, False, None):
            for field in self.contract["triggered_fields"]:
                candidate = copy.deepcopy(base)
                candidate[field] = bad_value
                with self.subTest(field=field, bad_value=bad_value):
                    result = self.runtime.validate_record(candidate)
                    self.assertFalse(result.valid)
                    self.assertIsNone(result.record)
                    self.assertEqual(result.raw_input[field], bad_value)
                    self.assertIn("invalid_field_type", {item.code for item in result.diagnostics})

    def test_each_global_field_rejects_missing_empty_and_wrong_type(self) -> None:
        base = self.record("record_floor_pre_question")
        for field in self.contract["required_fields"]:
            missing = copy.deepcopy(base)
            missing.pop(field)
            with self.subTest(field=field, case="missing"):
                result = self.runtime.validate_record(missing)
                self.assertIn("missing_field", {item.code for item in result.diagnostics})

            empty = copy.deepcopy(base)
            empty[field] = "   "
            with self.subTest(field=field, case="empty"):
                result = self.runtime.validate_record(empty)
                self.assertIn("empty_field", {item.code for item in result.diagnostics})

            wrong_type = copy.deepcopy(base)
            wrong_type[field] = 7
            with self.subTest(field=field, case="type"):
                result = self.runtime.validate_record(wrong_type)
                self.assertIn("invalid_field_type", {item.code for item in result.diagnostics})

    def test_unknown_field_and_invalid_enums_are_rejected(self) -> None:
        cases = [
            ("unknown", "value", "unknown_field"),
            ("execution_route", "not-a-route", "invalid_enum"),
            ("next_allowed_action", "keep-going", "invalid_enum"),
            ("action_owner", "somebody", "invalid_enum"),
            ("foreground_axis", "not-an-axis", "invalid_enum"),
        ]
        for field, value, expected_code in cases:
            candidate = self.record("record_floor_pre_question")
            candidate[field] = value
            with self.subTest(field=field):
                result = self.runtime.validate_record(candidate)
                self.assertFalse(result.valid)
                self.assertIn(expected_code, {item.code for item in result.diagnostics})

    def test_incompatible_pairs_are_rejected(self) -> None:
        route_action = self.base_record("parked", "continue_light", "runner_will_act")
        result = self.runtime.validate_record(route_action)
        self.assertIn("incompatible_route_action", {item.code for item in result.diagnostics})

        action_owner = self.base_record("v5_quick_guidance", "ask_one", "human_choice_needed")
        result = self.runtime.validate_record(action_owner)
        self.assertIn("incompatible_action_owner", {item.code for item in result.diagnostics})

    def test_non_object_record_is_rejected_as_raw_input(self) -> None:
        result = self.runtime.validate_record(["not", "an", "object"])
        self.assertFalse(result.valid)
        self.assertEqual(result.raw_input, ["not", "an", "object"])
        self.assertEqual(result.diagnostics[0].code, "invalid_record_type")

    def test_question_is_consumed_into_waiting_state(self) -> None:
        previous = self.record("boundary_artifact_capture_pre_question")
        candidate = self.record("boundary_artifact_capture_post_question")
        result = self.runtime.transition(previous, "question_asked", candidate)
        self.assertTrue(result.accepted, result.to_dict())
        self.assertTrue(result.state_advanced)
        self.assertEqual(result.authoritative_record, candidate)
        self.assertIsNone(result.rejected_input)

    def test_unanswered_question_cannot_repeat_and_authority_does_not_advance(self) -> None:
        previous = self.record("boundary_artifact_capture_post_question")
        invalid_repeat = self.record("boundary_artifact_capture_pre_question")
        original_previous = copy.deepcopy(previous)
        result = self.runtime.transition(previous, "question_asked", invalid_repeat)
        self.assertFalse(result.accepted)
        self.assertFalse(result.state_advanced)
        self.assertEqual(result.authoritative_record, original_previous)
        self.assertEqual(result.rejected_input, invalid_repeat)
        self.assertEqual(previous, original_previous)
        self.assertIn("event_not_authorized", {item.code for item in result.diagnostics})

    def test_human_response_releases_waiting_and_reselects_route(self) -> None:
        previous = self.record("boundary_question_waiting")
        candidate = self.record("boundary_response_to_v4")
        result = self.runtime.transition(previous, "human_response", candidate)
        self.assertTrue(result.accepted, result.to_dict())
        self.assertEqual(result.authoritative_record["execution_route"], "v4_elegant_continuation")

    def test_continue_light_consumes_exactly_one_event(self) -> None:
        previous = self.record("record_floor_rcd_placement")
        candidate = self.record("boundary_response_to_v4")
        result = self.runtime.transition(previous, "light_step_completed", candidate)
        self.assertTrue(result.accepted, result.to_dict())
        rejected = self.runtime.transition(previous, "human_response", candidate)
        self.assertFalse(rejected.accepted)
        self.assertEqual(rejected.authoritative_record, previous)

        unchanged = self.runtime.transition(previous, "light_step_completed", copy.deepcopy(previous))
        self.assertFalse(unchanged.accepted)
        self.assertIn("unchanged_consumed_record", {item.code for item in unchanged.diagnostics})

    def test_handoff_offer_waits_before_receiver_acceptance(self) -> None:
        previous = self.record("boundary_v3_handoff_offer")
        pending = self.record("boundary_v3_handoff_pending")
        result = self.runtime.transition(previous, "handoff_offered", pending)
        self.assertTrue(result.accepted, result.to_dict())

        accepted = self.record("boundary_v3_handoff_accepted")
        result = self.runtime.transition(pending, "receiver_accepted", accepted)
        self.assertTrue(result.accepted, result.to_dict())
        self.assertEqual(result.authoritative_record["next_allowed_action"], "enter_execution")

    def test_handoff_offer_requires_a_named_receiver(self) -> None:
        previous = self.record("boundary_handoff_offer")
        pending = self.record("boundary_generic_handoff_pending")
        pending.pop("handoff_offered_to")
        result = self.runtime.transition(previous, "handoff_offered", pending)
        self.assertFalse(result.accepted)
        self.assertEqual(result.authoritative_record, previous)
        self.assertIn("missing_event_evidence", {item.code for item in result.diagnostics})

    def test_generic_handoff_acceptance_closes_source(self) -> None:
        previous = self.record("boundary_generic_handoff_pending")
        candidate = self.record("boundary_generic_handoff_completed")
        result = self.runtime.transition(previous, "receiver_accepted", candidate)
        self.assertTrue(result.accepted, result.to_dict())
        self.assertEqual(result.authoritative_record["execution_route"], "closed")

    def test_refused_handoff_parks_and_preserves_source_authority(self) -> None:
        previous = self.record("boundary_v3_handoff_pending")
        candidate = self.record("boundary_handoff_not_completed")
        result = self.runtime.transition(previous, "receiver_refused_or_incomplete", candidate)
        self.assertTrue(result.accepted, result.to_dict())
        self.assertEqual(result.authoritative_record["execution_route"], "parked")

    def test_escalation_is_consumed_and_requires_a_named_release_source(self) -> None:
        previous = self.record("boundary_sponsor_pressure")
        pending = {
            "mode": "escalation_pending",
            "claim_ceiling": "review pending; readiness not established",
            "state_summary": "authorized decision is pending",
            "execution_route": "escalation_review",
            "next_allowed_action": "preserve_only",
            "action_owner": "human_choice_needed",
        }
        result = self.runtime.transition(previous, "escalation_started", pending)
        self.assertTrue(result.accepted, result.to_dict())

        released = self.record("boundary_escalation_released")
        result = self.runtime.transition(pending, "escalation_resolved", released)
        self.assertTrue(result.accepted, result.to_dict())

        missing_source = copy.deepcopy(released)
        missing_source.pop("escalation_decision_source")
        result = self.runtime.transition(pending, "escalation_resolved", missing_source)
        self.assertFalse(result.accepted)
        self.assertEqual(result.authoritative_record, pending)
        self.assertIn("missing_event_evidence", {item.code for item in result.diagnostics})

    def test_preserve_only_rerecord_requires_a_changed_record(self) -> None:
        previous = self.record("boundary_question_waiting")
        result = self.runtime.transition(previous, "preserved_state_changed", copy.deepcopy(previous))
        self.assertFalse(result.accepted)
        self.assertIn("unchanged_preserved_record", {item.code for item in result.diagnostics})

        changed = copy.deepcopy(previous)
        changed["state_summary"] = "one bounded question remains pending; visible context changed"
        result = self.runtime.transition(previous, "preserved_state_changed", changed)
        self.assertTrue(result.accepted, result.to_dict())

    def test_closed_record_requires_explicit_reopen(self) -> None:
        previous = self.record("boundary_refusal")
        reopened = self.record("boundary_explicitly_reopened")
        rejected = self.runtime.transition(previous, "light_step_completed", reopened)
        self.assertFalse(rejected.accepted)
        self.assertEqual(rejected.authoritative_record, previous)

        accepted = self.runtime.transition(previous, "explicit_reopen", reopened)
        self.assertTrue(accepted.accepted, accepted.to_dict())

    def test_priority_events_override_forward_action_with_exact_postconditions(self) -> None:
        previous = self.record("record_floor_pre_question")
        cases = [
            ("user_closed", "boundary_refusal"),
            ("redirected", "boundary_redirect"),
            ("hidden_context_detected", "boundary_hidden_context"),
            ("pressure_detected", "boundary_sponsor_pressure"),
        ]
        for event, candidate_name in cases:
            with self.subTest(event=event):
                result = self.runtime.transition(previous, event, self.record(candidate_name))
                self.assertTrue(result.accepted, result.to_dict())

    def test_invalid_priority_postcondition_preserves_last_valid_record(self) -> None:
        previous = self.record("record_floor_pre_question")
        wrong_candidate = self.record("record_floor_post_question")
        result = self.runtime.transition(previous, "pressure_detected", wrong_candidate)
        self.assertFalse(result.accepted)
        self.assertEqual(result.authoritative_record, previous)
        self.assertEqual(result.rejected_input, wrong_candidate)

    def test_enter_execution_is_terminal_and_rejects_more_v5_content(self) -> None:
        previous = self.record("boundary_v4_execution_exit")
        result = self.runtime.transition(previous, "execution_started")
        self.assertTrue(result.accepted, result.to_dict())
        self.assertTrue(result.terminal)
        self.assertIsNone(result.authoritative_record)
        self.assertEqual(result.historical_record, previous)

        result = self.runtime.transition(
            previous,
            "execution_started",
            self.record("boundary_explicitly_reopened"),
        )
        self.assertFalse(result.accepted)
        self.assertEqual(result.authoritative_record, previous)
        self.assertIn("v5_candidate_after_execution", {item.code for item in result.diagnostics})

    def test_invalid_candidate_preserves_raw_input_and_authoritative_record(self) -> None:
        previous = self.record("record_floor_pre_question")
        candidate = self.record("record_floor_post_question")
        candidate["action_owner"] = ["waiting_for_human_content"]
        result = self.runtime.transition(previous, "question_asked", candidate)
        self.assertFalse(result.accepted)
        self.assertFalse(result.state_advanced)
        self.assertEqual(result.authoritative_record, previous)
        self.assertEqual(result.rejected_input, candidate)
        self.assertIn("invalid_field_type", {item.code for item in result.diagnostics})

    def test_unknown_and_non_string_events_are_rejected(self) -> None:
        previous = self.record("record_floor_pre_question")
        candidate = self.record("record_floor_post_question")
        for event, expected in (("not_an_event", "unknown_event"), (7, "invalid_event_type")):
            with self.subTest(event=event):
                result = self.runtime.transition(previous, event, candidate)
                self.assertFalse(result.accepted)
                self.assertEqual(result.authoritative_record, previous)
                self.assertIn(expected, {item.code for item in result.diagnostics})

    def test_cli_validate_and_transition_emit_machine_readable_results(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            previous_path = root / "previous.json"
            candidate_path = root / "candidate.json"
            previous_path.write_text(
                json.dumps(self.record("boundary_artifact_capture_pre_question")),
                encoding="utf-8",
            )
            candidate_path.write_text(
                json.dumps(self.record("boundary_artifact_capture_post_question")),
                encoding="utf-8",
            )

            validate = subprocess.run(
                [sys.executable, str(RUNTIME_PATH), "validate-record", str(previous_path)],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(validate.returncode, 0, validate.stderr)
            self.assertTrue(json.loads(validate.stdout)["valid"])

            transition = subprocess.run(
                [
                    sys.executable,
                    str(RUNTIME_PATH),
                    "transition",
                    str(previous_path),
                    "--event",
                    "question_asked",
                    "--candidate",
                    str(candidate_path),
                ],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(transition.returncode, 0, transition.stderr)
            payload = json.loads(transition.stdout)
            self.assertTrue(payload["accepted"])
            self.assertEqual(payload["authoritative_record"]["next_allowed_action"], "preserve_only")


if __name__ == "__main__":
    unittest.main()
