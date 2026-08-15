import ast
import copy
import hashlib
import importlib.util
import json
import re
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
ACCEPTANCE_PATH = TEST_DIR.parents[3] / "acceptance-contract-v1" / "candidate-v3-acceptance.json"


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


def _heading_anchors(markdown: str) -> set[str]:
    anchors: set[str] = set()
    for line in markdown.splitlines():
        if not re.match(r"^#{1,6} +", line):
            continue
        heading = re.sub(r"^#{1,6} +", "", line).strip().lower()
        heading = re.sub(r"[^a-z0-9 _-]", "", heading)
        anchors.add(re.sub(r"[ _]+", "-", heading))
    return anchors


class V5RuntimeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.module = _load_runtime_module()
        cls.contract = cls.module.load_contract(CONTRACT_PATH)
        cls.runtime = cls.module.V5Runtime(cls.contract)
        cls.records = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))["records"]
        cls.acceptance = json.loads(ACCEPTANCE_PATH.read_text(encoding="utf-8"))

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

    def assert_trace_resolves(self, contract: dict) -> None:
        runtime_tree = ast.parse(RUNTIME_PATH.read_text(encoding="utf-8"))
        top_level_functions = {
            node.name for node in runtime_tree.body if isinstance(node, ast.FunctionDef)
        }
        classes = {
            node.name: {
                child.name for child in node.body if isinstance(child, ast.FunctionDef)
            }
            for node in runtime_tree.body
            if isinstance(node, ast.ClassDef)
        }
        diagnostic_codes: set[str] = set()
        for node in ast.walk(runtime_tree):
            if not isinstance(node, ast.Call):
                continue
            function_name = (
                node.func.attr
                if isinstance(node.func, ast.Attribute)
                else node.func.id
                if isinstance(node.func, ast.Name)
                else None
            )
            if function_name != "_diagnostic" or not node.args:
                continue
            code_argument = node.args[0]
            if isinstance(code_argument, ast.Constant) and isinstance(
                code_argument.value, str
            ):
                diagnostic_codes.add(code_argument.value)

        def contract_branch_exists(path: str) -> bool:
            current: object = contract
            for segment in path.split("."):
                if not isinstance(current, dict) or segment not in current:
                    return False
                current = current[segment]
            return True

        def runtime_rule_resolves(rule: str) -> bool:
            kind, separator, name = rule.partition(":")
            if not separator or not name:
                return False
            if kind == "function":
                return name in top_level_functions
            if kind == "class":
                return name in classes
            if kind == "method":
                class_name, dot, method_name = name.partition(".")
                return bool(dot) and method_name in classes.get(class_name, set())
            if kind == "contract":
                return contract_branch_exists(name)
            if kind == "diagnostic":
                return name in diagnostic_codes
            return False

        traces = {
            entry["acceptance_requirement"]: entry
            for entry in contract["requirement_trace"]
        }
        acceptance_requirements = {
            entry["id"]: entry for entry in self.acceptance["requirements"]
        }
        self.assertEqual(set(traces), set(acceptance_requirements))

        local_source_replacements = {
            "A-STRICT-JSON": {"v5-executable-runtime.md#cli"},
            "A-RESULT-CLAIMS": {
                "v5-executable-runtime.md#reviewed-contract-identity",
                "v5-executable-runtime.md#public-library-operations",
            },
            "A-CONTRACT-SHAPE": {"v5-executable-runtime.md#machine-contract-shape"},
            "A-REQUIREMENT-TRACE": {"v5-executable-runtime.md#requirement-trace"},
            "A-JUDGMENT-BOUNDARY": {
                "v5-executable-runtime.md#judgment-boundary-and-non-goals"
            },
        }

        repo_root = _repo_root()
        normative_base = repo_root / contract["source"]["base_path"]
        local_spec = TEST_DIR.parents[1] / "specifications" / "v5-executable-runtime.md"
        collected_tests = set(unittest.TestLoader().getTestCaseNames(type(self)))

        for requirement_id, acceptance_requirement in acceptance_requirements.items():
            entry = traces[requirement_id]
            frozen_normative_sources = {
                source
                for source in acceptance_requirement["sources"]
                if not source.startswith("candidate-v2/")
            }
            self.assertLessEqual(
                frozen_normative_sources,
                set(entry["sources"]),
                requirement_id,
            )
            self.assertLessEqual(
                local_source_replacements.get(requirement_id, set()),
                set(entry["sources"]),
                requirement_id,
            )

            for source in entry["sources"]:
                filename, separator, anchor = source.partition("#")
                path = local_spec if filename == local_spec.name else normative_base / filename
                self.assertTrue(path.is_file(), source)
                if separator:
                    self.assertIn(anchor, _heading_anchors(path.read_text(encoding="utf-8")), source)

            for runtime_rule in entry["runtime_rules"]:
                self.assertTrue(runtime_rule_resolves(runtime_rule), runtime_rule)

            for test_name in entry["positive_tests"] + entry["negative_tests"]:
                self.assertIn(test_name, collected_tests, test_name)

    def assert_rejected_preserving(
        self,
        previous: dict,
        event: object,
        candidate: object,
        expected_code: str | None = None,
    ) -> None:
        original = copy.deepcopy(previous)
        result = self.runtime.transition(previous, event, candidate)
        self.assertFalse(result.contract_accepted, result.to_dict())
        self.assertFalse(result.state_advanced)
        self.assertEqual(result.authoritative_record, original)
        self.assertEqual(result.rejected_input, candidate)
        self.assertEqual(previous, original)
        if expected_code is not None:
            self.assertIn(expected_code, {item.code for item in result.diagnostics})

    def source_state_records(self) -> dict[str, dict]:
        pending_escalation = {
            "mode": "escalation_pending",
            "claim_ceiling": "review pending; readiness not established",
            "state_summary": "authorized decision is pending",
            "execution_route": "escalation_review",
            "next_allowed_action": "preserve_only",
            "action_owner": "human_choice_needed",
        }
        return {
            "closed": self.record("boundary_refusal"),
            "pending_handoff": self.record("boundary_generic_handoff_pending"),
            "pending_escalation": pending_escalation,
            "ordinary_preserve": self.record("boundary_question_waiting"),
            "ask_ready": self.record("record_floor_pre_question"),
            "light_ready": self.record("record_floor_rcd_placement"),
            "handoff_ready": self.record("boundary_handoff_offer"),
            "execution_ready": self.record("boundary_v4_execution_exit"),
            "escalation_ready": self.record("boundary_sponsor_pressure"),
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

    def test_transition_rules_and_requirement_trace_are_total(self) -> None:
        self.assertEqual(set(self.contract["transition_rules"]), set(self.contract["events"]))
        self.assertEqual(
            set(self.contract["source_state_event_matrix"]),
            {
                "closed",
                "pending_handoff",
                "pending_escalation",
                "ordinary_preserve",
                "ask_ready",
                "light_ready",
                "handoff_ready",
                "execution_ready",
                "escalation_ready",
            },
        )
        trace_ids = [entry["id"] for entry in self.contract["requirement_trace"]]
        self.assertEqual(len(trace_ids), len(set(trace_ids)))
        for entry in self.contract["requirement_trace"]:
            self.assertTrue(entry["acceptance_requirement"])
            self.assertTrue(entry["sources"])
            self.assertTrue(entry["runtime_rules"])
            for test_name in entry["positive_tests"] + entry["negative_tests"]:
                self.assertTrue(hasattr(self, test_name), test_name)

    def test_tampered_contract_requires_explicit_development_mode(self) -> None:
        tampered = copy.deepcopy(self.contract)
        tampered["contract_version"] = "unreviewed-local-change"
        with self.assertRaisesRegex(ValueError, "reviewed conformance identity"):
            self.module.V5Runtime(tampered)

        development = self.module.V5Runtime(tampered, verify_contract=False)
        result = development.validate_record(self.record("record_floor_pre_question"))
        self.assertTrue(result.valid)
        identity = result.to_dict()["contract_identity"]
        self.assertFalse(identity["verified"])
        self.assertFalse(identity["digest_matches_reviewed"])
        self.assertEqual(identity["mode"], "development")

    def test_transition_result_names_contract_acceptance_and_claim_boundary(self) -> None:
        result = self.runtime.transition(
            self.record("boundary_artifact_capture_pre_question"),
            "question_asked",
            self.record("boundary_artifact_capture_post_question"),
        )
        payload = result.to_dict()
        self.assertTrue(payload["contract_accepted"])
        self.assertNotIn("accepted", payload)
        self.assertFalse(payload["event_assertion_verified"])
        self.assertTrue(payload["contract_identity"]["verified"])
        self.assertTrue(payload["contract_identity"]["digest_matches_reviewed"])
        self.assertEqual(payload["contract_identity"]["mode"], "conformance")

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
            if field == "handoff_accepted_by":
                candidate = self.record("boundary_v3_handoff_accepted")
            else:
                candidate = copy.deepcopy(base)
                candidate[field] = "quick_contact" if field == "foreground_axis" else "visible value"
                if field == "handoff_offered_to":
                    candidate["source_authority"] = "source remains authoritative"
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

    def test_each_triggered_field_rejects_empty_string(self) -> None:
        base = self.record("record_floor_pre_question")
        for field in self.contract["triggered_fields"]:
            candidate = copy.deepcopy(base)
            candidate[field] = ""
            with self.subTest(field=field):
                result = self.runtime.validate_record(candidate)
                self.assertFalse(result.valid)
                self.assertIn("empty_field", {item.code for item in result.diagnostics})

    def test_literal_non_empty_rule_does_not_trim_open_text(self) -> None:
        candidate = self.record("record_floor_pre_question")
        candidate["state_summary"] = "   "
        self.assertTrue(self.runtime.validate_record(candidate).valid)

        candidate["foreground_axis"] = "   "
        result = self.runtime.validate_record(candidate)
        self.assertFalse(result.valid)
        self.assertIn("invalid_enum", {item.code for item in result.diagnostics})

    def test_each_global_field_rejects_missing_empty_and_wrong_type(self) -> None:
        base = self.record("record_floor_pre_question")
        for field in self.contract["required_fields"]:
            missing = copy.deepcopy(base)
            missing.pop(field)
            with self.subTest(field=field, case="missing"):
                result = self.runtime.validate_record(missing)
                self.assertIn("missing_field", {item.code for item in result.diagnostics})

            empty = copy.deepcopy(base)
            empty[field] = ""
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

    def test_every_declared_and_absent_compatibility_pair(self) -> None:
        for route in self.contract["routes"]:
            allowed_actions = set(self.contract["route_action_compatibility"][route])
            for action in self.contract["actions"]:
                owner = self.contract["action_owner_compatibility"][action][0]
                result = self.runtime.validate_record(self.base_record(route, action, owner))
                with self.subTest(kind="route_action", route=route, action=action):
                    self.assertEqual(result.valid, action in allowed_actions, result.to_dict())

        for action in self.contract["actions"]:
            route = next(
                route
                for route, actions in self.contract["route_action_compatibility"].items()
                if action in actions
            )
            allowed_owners = set(self.contract["action_owner_compatibility"][action])
            for owner in self.contract["owners"]:
                result = self.runtime.validate_record(self.base_record(route, action, owner))
                with self.subTest(kind="action_owner", action=action, owner=owner):
                    self.assertEqual(result.valid, owner in allowed_owners, result.to_dict())

    def test_non_object_record_is_rejected_as_raw_input(self) -> None:
        result = self.runtime.validate_record(["not", "an", "object"])
        self.assertFalse(result.valid)
        self.assertEqual(result.raw_input, ["not", "an", "object"])
        self.assertEqual(result.diagnostics[0].code, "invalid_record_type")

    def test_question_is_consumed_into_waiting_state(self) -> None:
        previous = self.record("boundary_artifact_capture_pre_question")
        candidate = self.record("boundary_artifact_capture_post_question")
        result = self.runtime.transition(previous, "question_asked", candidate)
        self.assertTrue(result.contract_accepted, result.to_dict())
        self.assertTrue(result.state_advanced)
        self.assertEqual(result.authoritative_record, candidate)
        self.assertIsNone(result.rejected_input)

    def test_unanswered_question_cannot_repeat_and_authority_does_not_advance(self) -> None:
        previous = self.record("boundary_artifact_capture_post_question")
        invalid_repeat = self.record("boundary_artifact_capture_pre_question")
        original_previous = copy.deepcopy(previous)
        result = self.runtime.transition(previous, "question_asked", invalid_repeat)
        self.assertFalse(result.contract_accepted)
        self.assertFalse(result.state_advanced)
        self.assertEqual(result.authoritative_record, original_previous)
        self.assertEqual(result.rejected_input, invalid_repeat)
        self.assertEqual(previous, original_previous)
        self.assertIn("event_not_authorized", {item.code for item in result.diagnostics})

    def test_human_response_releases_waiting_and_reselects_route(self) -> None:
        previous = self.record("boundary_question_waiting")
        candidate = self.record("boundary_response_to_v4")
        result = self.runtime.transition(previous, "human_response", candidate)
        self.assertTrue(result.contract_accepted, result.to_dict())
        self.assertEqual(result.authoritative_record["execution_route"], "v4_elegant_continuation")

    def test_continue_light_consumes_exactly_one_event(self) -> None:
        previous = self.record("record_floor_rcd_placement")
        candidate = self.record("boundary_response_to_v4")
        result = self.runtime.transition(previous, "light_step_completed", candidate)
        self.assertTrue(result.contract_accepted, result.to_dict())
        rejected = self.runtime.transition(previous, "human_response", candidate)
        self.assertFalse(rejected.contract_accepted)
        self.assertEqual(rejected.authoritative_record, previous)

        unchanged = self.runtime.transition(previous, "light_step_completed", copy.deepcopy(previous))
        self.assertFalse(unchanged.contract_accepted)
        self.assertIn("unchanged_transition_record", {item.code for item in unchanged.diagnostics})

    def test_handoff_offer_waits_before_receiver_acceptance(self) -> None:
        previous = self.record("boundary_v3_handoff_offer")
        pending = self.record("boundary_v3_handoff_pending")
        result = self.runtime.transition(previous, "handoff_offered", pending)
        self.assertTrue(result.contract_accepted, result.to_dict())

        accepted = self.record("boundary_v3_handoff_accepted")
        result = self.runtime.transition(pending, "receiver_accepted", accepted)
        self.assertTrue(result.contract_accepted, result.to_dict())
        self.assertEqual(result.authoritative_record["next_allowed_action"], "enter_execution")

    def test_handoff_offer_requires_a_named_receiver(self) -> None:
        previous = self.record("boundary_handoff_offer")
        pending = self.record("boundary_generic_handoff_pending")
        pending.pop("handoff_offered_to")
        result = self.runtime.transition(previous, "handoff_offered", pending)
        self.assertFalse(result.contract_accepted)
        self.assertEqual(result.authoritative_record, previous)
        self.assertIn("missing_event_evidence", {item.code for item in result.diagnostics})

    def test_generic_handoff_acceptance_closes_source(self) -> None:
        previous = self.record("boundary_generic_handoff_pending")
        candidate = self.record("boundary_generic_handoff_completed")
        result = self.runtime.transition(previous, "receiver_accepted", candidate)
        self.assertTrue(result.contract_accepted, result.to_dict())
        self.assertEqual(result.authoritative_record["execution_route"], "closed")

    def test_refused_handoff_parks_and_preserves_source_authority(self) -> None:
        previous = self.record("boundary_v3_handoff_pending")
        candidate = self.record("boundary_handoff_not_completed")
        candidate["handoff_offered_to"] = previous["handoff_offered_to"]
        result = self.runtime.transition(previous, "receiver_refused_or_incomplete", candidate)
        self.assertTrue(result.contract_accepted, result.to_dict())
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
        self.assertTrue(result.contract_accepted, result.to_dict())

        released = self.record("boundary_escalation_released")
        result = self.runtime.transition(pending, "escalation_resolved", released)
        self.assertTrue(result.contract_accepted, result.to_dict())

        missing_source = copy.deepcopy(released)
        missing_source.pop("escalation_decision_source")
        result = self.runtime.transition(pending, "escalation_resolved", missing_source)
        self.assertFalse(result.contract_accepted)
        self.assertEqual(result.authoritative_record, pending)
        self.assertIn("missing_event_evidence", {item.code for item in result.diagnostics})

    def test_preserve_only_rerecord_requires_a_changed_record(self) -> None:
        previous = self.record("boundary_question_waiting")
        result = self.runtime.transition(previous, "preserved_state_changed", copy.deepcopy(previous))
        self.assertFalse(result.contract_accepted)
        self.assertIn("unchanged_transition_record", {item.code for item in result.diagnostics})

        changed = copy.deepcopy(previous)
        changed["state_summary"] = "one bounded question remains pending; visible context changed"
        result = self.runtime.transition(previous, "preserved_state_changed", changed)
        self.assertTrue(result.contract_accepted, result.to_dict())

    def test_closed_record_requires_explicit_reopen(self) -> None:
        previous = self.record("boundary_refusal")
        reopened = self.record("boundary_explicitly_reopened")
        rejected = self.runtime.transition(previous, "light_step_completed", reopened)
        self.assertFalse(rejected.contract_accepted)
        self.assertEqual(rejected.authoritative_record, previous)

        accepted = self.runtime.transition(previous, "explicit_reopen", reopened)
        self.assertTrue(accepted.contract_accepted, accepted.to_dict())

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
                self.assertTrue(result.contract_accepted, result.to_dict())

    def test_invalid_priority_postcondition_preserves_last_valid_record(self) -> None:
        previous = self.record("record_floor_pre_question")
        wrong_candidate = self.record("record_floor_post_question")
        result = self.runtime.transition(previous, "pressure_detected", wrong_candidate)
        self.assertFalse(result.contract_accepted)
        self.assertEqual(result.authoritative_record, previous)
        self.assertEqual(result.rejected_input, wrong_candidate)

    def test_enter_execution_is_terminal_and_rejects_more_v5_content(self) -> None:
        previous = self.record("boundary_v4_execution_exit")
        result = self.runtime.transition(previous, "execution_started")
        self.assertTrue(result.contract_accepted, result.to_dict())
        self.assertTrue(result.terminal)
        self.assertIsNone(result.authoritative_record)
        self.assertEqual(result.historical_record, previous)

        result = self.runtime.transition(
            previous,
            "execution_started",
            self.record("boundary_explicitly_reopened"),
        )
        self.assertFalse(result.contract_accepted)
        self.assertEqual(result.authoritative_record, previous)
        self.assertIn("v5_candidate_after_execution", {item.code for item in result.diagnostics})

    def test_invalid_candidate_preserves_raw_input_and_authoritative_record(self) -> None:
        previous = self.record("record_floor_pre_question")
        candidate = self.record("record_floor_post_question")
        candidate["action_owner"] = ["waiting_for_human_content"]
        result = self.runtime.transition(previous, "question_asked", candidate)
        self.assertFalse(result.contract_accepted)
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
                self.assertFalse(result.contract_accepted)
                self.assertEqual(result.authoritative_record, previous)
                self.assertIn(expected, {item.code for item in result.diagnostics})

    def test_closed_state_rejects_every_non_reopen_event(self) -> None:
        previous = self.record("boundary_refusal")
        reopened = self.record("boundary_explicitly_reopened")
        for event in self.contract["events"]:
            if event == "explicit_reopen":
                continue
            candidate = None if event == "execution_started" else copy.deepcopy(reopened)
            with self.subTest(event=event):
                self.assert_rejected_preserving(
                    previous,
                    event,
                    candidate,
                    "event_not_authorized",
                )

    def test_explicit_reopen_releases_closed_and_ordinary_preserve_only(self) -> None:
        reopened = self.record("boundary_explicitly_reopened")
        for previous_name in (
            "boundary_refusal",
            "boundary_question_waiting",
            "boundary_hidden_context",
        ):
            with self.subTest(previous=previous_name):
                result = self.runtime.transition(
                    self.record(previous_name),
                    "explicit_reopen",
                    reopened,
                )
                self.assertTrue(result.contract_accepted, result.to_dict())

        self.assert_rejected_preserving(
            self.record("record_floor_pre_question"),
            "explicit_reopen",
            reopened,
            "event_not_authorized",
        )

    def test_handoff_offer_accepts_both_waiting_owners(self) -> None:
        cases = (
            ("boundary_handoff_offer", "boundary_generic_handoff_pending"),
            ("boundary_v3_handoff_offer", "boundary_v3_handoff_pending"),
        )
        for previous_name, pending_name in cases:
            for owner in ("waiting_for_human_content", "human_choice_needed"):
                pending = self.record(pending_name)
                pending["action_owner"] = owner
                with self.subTest(previous=previous_name, owner=owner):
                    result = self.runtime.transition(
                        self.record(previous_name),
                        "handoff_offered",
                        pending,
                    )
                    self.assertTrue(result.contract_accepted, result.to_dict())

    def test_receiver_label_continuity(self) -> None:
        previous = self.record("boundary_v3_handoff_pending")
        accepted = self.record("boundary_v3_handoff_accepted")
        accepted["handoff_accepted_by"] = "different receiving runner"
        self.assert_rejected_preserving(
            previous,
            "receiver_accepted",
            accepted,
            "handoff_identity_mismatch",
        )

        refused = self.record("boundary_handoff_not_completed")
        refused["handoff_offered_to"] = "different receiving runner"
        self.assert_rejected_preserving(
            previous,
            "receiver_refused_or_incomplete",
            refused,
            "handoff_identity_mismatch",
        )

    def test_handoff_lifecycle_requires_authority_evidence(self) -> None:
        offered = self.record("boundary_handoff_offer")
        pending = self.record("boundary_generic_handoff_pending")
        missing_pending_authority = copy.deepcopy(pending)
        missing_pending_authority.pop("source_authority")
        self.assert_rejected_preserving(
            offered,
            "handoff_offered",
            missing_pending_authority,
            "missing_event_evidence",
        )

        completed = self.record("boundary_generic_handoff_completed")
        completed.pop("source_authority")
        self.assert_rejected_preserving(
            pending,
            "receiver_accepted",
            completed,
            "missing_event_evidence",
        )

        refused = self.record("boundary_handoff_not_completed")
        refused["handoff_offered_to"] = pending["handoff_offered_to"]
        refused.pop("source_authority")
        self.assert_rejected_preserving(
            pending,
            "receiver_refused_or_incomplete",
            refused,
            "missing_event_evidence",
        )

    def test_static_handoff_authority_invariant(self) -> None:
        phase_records = (
            "boundary_v3_handoff_offer",
            "boundary_v3_handoff_pending",
            "boundary_v3_handoff_accepted",
            "boundary_generic_handoff_pending",
            "boundary_generic_handoff_completed",
            "boundary_handoff_not_completed",
        )
        for record_name in phase_records:
            record = self.record(record_name)
            record.pop("source_authority")
            with self.subTest(record=record_name):
                result = self.runtime.validate_record(record)
                self.assertFalse(result.valid, result.to_dict())
                self.assertIn(
                    "missing_event_evidence",
                    {diagnostic.code for diagnostic in result.diagnostics},
                )

        authorityless_pending = self.record("boundary_generic_handoff_pending")
        authorityless_pending.pop("source_authority")
        pending_result = self.runtime.transition(
            authorityless_pending,
            "receiver_accepted",
            self.record("boundary_generic_handoff_completed"),
        )
        self.assertFalse(pending_result.contract_accepted)
        self.assertFalse(pending_result.state_advanced)
        self.assertIsNone(pending_result.authoritative_record)
        self.assertIn(
            "invalid_authoritative_record",
            {diagnostic.code for diagnostic in pending_result.diagnostics},
        )

        authorityless_accepted = self.record("boundary_v3_handoff_accepted")
        authorityless_accepted.pop("source_authority")
        accepted_result = self.runtime.transition(
            authorityless_accepted,
            "execution_started",
            None,
        )
        self.assertFalse(accepted_result.contract_accepted)
        self.assertFalse(accepted_result.state_advanced)
        self.assertIsNone(accepted_result.authoritative_record)
        self.assertIn(
            "invalid_authoritative_record",
            {diagnostic.code for diagnostic in accepted_result.diagnostics},
        )

        with tempfile.TemporaryDirectory() as temp_dir:
            record_path = Path(temp_dir) / "authorityless-pending.json"
            record_path.write_text(json.dumps(authorityless_pending), encoding="utf-8")
            cli = subprocess.run(
                [sys.executable, str(RUNTIME_PATH), "validate-record", str(record_path)],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(cli.returncode, 1, cli.stderr)
            payload = json.loads(cli.stdout)
            self.assertIn(
                "missing_event_evidence",
                {diagnostic["code"] for diagnostic in payload["diagnostics"]},
            )

    def test_historical_acceptance_survives_authorized_lifecycle_egress(self) -> None:
        def with_history(candidate_name: str, previous: dict) -> dict:
            candidate = self.record(candidate_name)
            candidate["handoff_accepted_by"] = previous["handoff_accepted_by"]
            candidate["source_authority"] = previous["source_authority"]
            return candidate

        for route in ("v3_full_basin", "v4_elegant_continuation"):
            accepted = self.record("boundary_v3_handoff_accepted")
            accepted["execution_route"] = route
            for event, candidate_name in (
                ("hidden_context_detected", "boundary_hidden_context"),
                ("pressure_detected", "boundary_sponsor_pressure"),
                ("redirected", "boundary_redirect"),
                ("user_closed", "boundary_refusal"),
            ):
                candidate = with_history(candidate_name, accepted)
                with self.subTest(route=route, event=event):
                    result = self.runtime.transition(accepted, event, candidate)
                    self.assertTrue(result.contract_accepted, result.to_dict())
                    self.assertTrue(result.state_advanced)

            dropped_history = self.record("boundary_hidden_context")
            with self.subTest(route=route, event="drop_history"):
                self.assert_rejected_preserving(
                    accepted,
                    "hidden_context_detected",
                    dropped_history,
                    "invalid_handoff_phase_evidence",
                )

        completed = self.record("boundary_generic_handoff_completed")
        reopened = with_history("boundary_explicitly_reopened", completed)
        result = self.runtime.transition(completed, "explicit_reopen", reopened)
        self.assertTrue(result.contract_accepted, result.to_dict())
        self.assertTrue(result.state_advanced)

    def test_human_response_requires_new_reason_for_ask_one(self) -> None:
        previous = self.record("boundary_question_waiting")
        renewed = self.record("record_floor_pre_question")
        renewed["state_summary"] = previous["state_summary"]
        self.assert_rejected_preserving(
            previous,
            "human_response",
            renewed,
            "missing_new_question_reason",
        )

        renewed["state_summary"] = "the response exposed one new bounded placement uncertainty"
        result = self.runtime.transition(previous, "human_response", renewed)
        self.assertTrue(result.contract_accepted, result.to_dict())

    def test_human_response_releases_all_ordinary_preserve_owners(self) -> None:
        candidate = self.record("boundary_response_to_v4")
        for owner in self.contract["action_owner_compatibility"]["preserve_only"]:
            previous = self.record("boundary_question_waiting")
            previous["action_owner"] = owner
            with self.subTest(owner=owner):
                result = self.runtime.transition(previous, "human_response", candidate)
                self.assertTrue(result.contract_accepted, result.to_dict())

    def test_pending_handoff_event_matrix(self) -> None:
        previous = self.record("boundary_generic_handoff_pending")
        refused = self.record("boundary_handoff_not_completed")
        refused["handoff_offered_to"] = previous["handoff_offered_to"]
        preserved = copy.deepcopy(previous)
        preserved["state_summary"] = "handoff remains pending; visible release conditions changed"
        redirected = copy.deepcopy(previous)
        redirected.update(
            {
                "mode": "handoff_redirected",
                "state_summary": "the pending handoff was explicitly redirected",
                "redirected_from": "original receiving context",
                "redirected_to": "revised receiving context constraints",
            }
        )
        allowed = {
            "receiver_accepted": self.record("boundary_generic_handoff_completed"),
            "receiver_refused_or_incomplete": refused,
            "preserved_state_changed": preserved,
            "redirected": redirected,
            "user_closed": self.record("boundary_refusal"),
        }
        for event, candidate in allowed.items():
            with self.subTest(kind="allowed", event=event):
                result = self.runtime.transition(previous, event, candidate)
                self.assertTrue(result.contract_accepted, result.to_dict())

        for event in set(self.contract["events"]) - set(allowed):
            candidate = None if event == "execution_started" else self.record("boundary_response_to_v4")
            with self.subTest(kind="rejected", event=event):
                self.assert_rejected_preserving(
                    previous,
                    event,
                    candidate,
                    "event_not_authorized",
                )

    def test_pending_escalation_event_matrix(self) -> None:
        previous = {
            "mode": "escalation_pending",
            "claim_ceiling": "review pending; readiness not established",
            "state_summary": "authorized decision is pending",
            "execution_route": "escalation_review",
            "next_allowed_action": "preserve_only",
            "action_owner": "human_choice_needed",
        }
        preserved = copy.deepcopy(previous)
        preserved["state_summary"] = "authorized decision remains pending; visible conditions changed"
        allowed = {
            "escalation_resolved": self.record("boundary_escalation_released"),
            "preserved_state_changed": preserved,
            "user_closed": self.record("boundary_refusal"),
        }
        for event, candidate in allowed.items():
            with self.subTest(kind="allowed", event=event):
                result = self.runtime.transition(previous, event, candidate)
                self.assertTrue(result.contract_accepted, result.to_dict())

        for event in set(self.contract["events"]) - set(allowed):
            candidate = None if event == "execution_started" else self.record("boundary_response_to_v4")
            with self.subTest(kind="rejected", event=event):
                self.assert_rejected_preserving(
                    previous,
                    event,
                    candidate,
                    "event_not_authorized",
                )

    def test_escalation_resolved_from_non_escalation_state_is_rejected(self) -> None:
        self.assert_rejected_preserving(
            self.record("boundary_question_waiting"),
            "escalation_resolved",
            self.record("boundary_escalation_released"),
            "event_not_authorized",
        )

    def test_receiver_accepted_without_prior_offer_is_rejected(self) -> None:
        self.assert_rejected_preserving(
            self.record("boundary_question_waiting"),
            "receiver_accepted",
            self.record("boundary_generic_handoff_completed"),
            "event_not_authorized",
        )

    def test_execution_started_from_non_execution_route_is_rejected(self) -> None:
        self.assert_rejected_preserving(
            self.record("record_floor_pre_question"),
            "execution_started",
            None,
            "event_not_authorized",
        )

    def test_redirect_requires_both_evidence_fields(self) -> None:
        previous = self.record("record_floor_pre_question")
        for missing in ("redirected_from", "redirected_to"):
            candidate = self.record("boundary_redirect")
            candidate.pop(missing)
            with self.subTest(missing=missing):
                self.assert_rejected_preserving(
                    previous,
                    "redirected",
                    candidate,
                    "missing_event_evidence",
                )

    def test_silence_or_time_cannot_fire_incomplete_handoff(self) -> None:
        previous = self.record("boundary_generic_handoff_pending")
        self.assert_rejected_preserving(
            previous,
            "silence_elapsed",
            self.record("boundary_handoff_not_completed"),
            "unknown_event",
        )

    def test_cli_rejects_non_finite_json(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            for token in ("NaN", "Infinity", "-Infinity"):
                path = Path(temp_dir) / f"{token.replace('-', 'minus')}.json"
                path.write_text(f'{{"mode": {token}}}', encoding="utf-8")
                result = subprocess.run(
                    [sys.executable, str(RUNTIME_PATH), "validate-record", str(path)],
                    check=False,
                    capture_output=True,
                    text=True,
                )
                with self.subTest(token=token):
                    self.assertEqual(result.returncode, 2)
                    self.assertEqual(result.stdout, "")
                    payload = json.loads(result.stderr)
                    self.assertIn("non-finite JSON constant", payload["error"])

    def test_cli_marks_explicit_development_contract_mode(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            contract_path = root / "contract.json"
            record_path = root / "record.json"
            tampered = copy.deepcopy(self.contract)
            tampered["contract_version"] = "unreviewed-local-change"
            contract_path.write_text(json.dumps(tampered), encoding="utf-8")
            record_path.write_text(
                json.dumps(self.record("record_floor_pre_question")),
                encoding="utf-8",
            )

            rejected = subprocess.run(
                [
                    sys.executable,
                    str(RUNTIME_PATH),
                    "--contract",
                    str(contract_path),
                    "validate-record",
                    str(record_path),
                ],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(rejected.returncode, 2)

            development = subprocess.run(
                [
                    sys.executable,
                    str(RUNTIME_PATH),
                    "--contract",
                    str(contract_path),
                    "--development-contract",
                    "validate-record",
                    str(record_path),
                ],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(development.returncode, 0, development.stderr)
            identity = json.loads(development.stdout)["contract_identity"]
            self.assertEqual(identity["mode"], "development")
            self.assertFalse(identity["verified"])
            self.assertFalse(identity["digest_matches_reviewed"])

    def test_contract_identity_modes_separate_verification_and_digest_match(self) -> None:
        conformance = self.module.V5Runtime(self.contract)
        conformance_identity = conformance.contract_identity.to_dict()
        self.assertEqual(conformance_identity["mode"], "conformance")
        self.assertTrue(conformance_identity["verified"])
        self.assertTrue(conformance_identity["digest_matches_reviewed"])

        canonical_development = self.module.V5Runtime(self.contract, verify_contract=False)
        development_identity = canonical_development.contract_identity.to_dict()
        self.assertEqual(development_identity["mode"], "development")
        self.assertFalse(development_identity["verified"])
        self.assertTrue(development_identity["digest_matches_reviewed"])

        with tempfile.TemporaryDirectory() as temp_dir:
            record_path = Path(temp_dir) / "record.json"
            record_path.write_text(
                json.dumps(self.record("record_floor_pre_question")),
                encoding="utf-8",
            )
            result = subprocess.run(
                [
                    sys.executable,
                    str(RUNTIME_PATH),
                    "--contract",
                    str(CONTRACT_PATH),
                    "--development-contract",
                    "validate-record",
                    str(record_path),
                ],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            cli_identity = json.loads(result.stdout)["contract_identity"]
            self.assertEqual(cli_identity, development_identity)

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
            self.assertTrue(payload["contract_accepted"])
            self.assertEqual(payload["authoritative_record"]["next_allowed_action"], "preserve_only")

    def test_frozen_acceptance_contract_hash_and_requirements(self) -> None:
        source = self.contract["acceptance_source"]
        self.assertEqual(source["contract_id"], self.acceptance["contract_id"])
        self.assertEqual(
            hashlib.sha256(ACCEPTANCE_PATH.read_bytes()).hexdigest(),
            source["sha256"],
        )
        traced = {entry["acceptance_requirement"] for entry in self.contract["requirement_trace"]}
        expected = {entry["id"] for entry in self.acceptance["requirements"]}
        self.assertEqual(traced, expected)

    def test_source_state_event_matrix_is_complete_and_exhaustive(self) -> None:
        expected = {
            entry["id"]: entry["authorized_events"]
            for entry in self.acceptance["source_state_classes_in_precedence_order"]
        }
        self.assertEqual(self.contract["source_state_event_matrix"], expected)
        records = self.source_state_records()
        self.assertEqual(set(records), set(expected))
        for state_class, previous in records.items():
            with self.subTest(state_class=state_class):
                self.assertEqual(
                    self.runtime._authorized_events(previous),
                    frozenset(expected[state_class]),
                )

    def test_nonpending_handoff_ready_may_name_receiver(self) -> None:
        previous = self.record("boundary_question_waiting")
        candidate = self.record("boundary_v3_handoff_offer")
        self.assertIn("handoff_offered_to", candidate)
        self.assertEqual(candidate["next_allowed_action"], "handoff_only")
        result = self.runtime.transition(previous, "human_response", candidate)
        self.assertTrue(result.contract_accepted, result.to_dict())
        self.assertFalse(self.runtime._is_pending_handoff(candidate))

    def test_candidate_side_pending_handoff_ingress_matrix(self) -> None:
        records = self.source_state_records()
        matrix = self.contract["source_state_event_matrix"]
        base_pending = self.record("boundary_generic_handoff_pending")

        for state_class, previous in records.items():
            for event in matrix[state_class]:
                candidate = copy.deepcopy(base_pending)
                candidate["state_summary"] = f"candidate pending handoff via {state_class}:{event}"
                expected_acceptance = state_class == "handoff_ready" and event == "handoff_offered"

                if state_class == "pending_handoff" and event == "preserved_state_changed":
                    candidate = copy.deepcopy(previous)
                    candidate["state_summary"] = "pending handoff conditions changed"
                    expected_acceptance = True
                elif state_class == "pending_handoff" and event == "redirected":
                    candidate = copy.deepcopy(previous)
                    candidate.update(
                        {
                            "state_summary": "pending handoff was explicitly redirected",
                            "redirected_from": "original handoff scope",
                            "redirected_to": "revised handoff scope",
                        }
                    )
                    expected_acceptance = True

                with self.subTest(state_class=state_class, event=event):
                    result = self.runtime.transition(previous, event, candidate)
                    self.assertEqual(result.contract_accepted, expected_acceptance, result.to_dict())
                    if not expected_acceptance:
                        self.assertFalse(result.state_advanced)
                        self.assertEqual(result.authoritative_record, previous)

    def test_candidate_side_pending_escalation_ingress_matrix(self) -> None:
        records = self.source_state_records()
        matrix = self.contract["source_state_event_matrix"]
        base_pending = copy.deepcopy(records["pending_escalation"])

        for state_class, previous in records.items():
            for event in matrix[state_class]:
                candidate = copy.deepcopy(base_pending)
                candidate["state_summary"] = f"candidate pending escalation via {state_class}:{event}"
                expected_acceptance = state_class == "escalation_ready" and event == "escalation_started"

                if state_class == "pending_escalation" and event == "preserved_state_changed":
                    candidate = copy.deepcopy(previous)
                    candidate["state_summary"] = "pending escalation conditions changed"
                    expected_acceptance = True

                with self.subTest(state_class=state_class, event=event):
                    result = self.runtime.transition(previous, event, candidate)
                    self.assertEqual(result.contract_accepted, expected_acceptance, result.to_dict())
                    if not expected_acceptance:
                        self.assertFalse(result.state_advanced)
                        self.assertEqual(result.authoritative_record, previous)

    def test_pending_state_owner_invariants(self) -> None:
        pending_handoff = self.record("boundary_generic_handoff_pending")
        pending_handoff["action_owner"] = "session_close_or_record"
        result = self.runtime.validate_record(pending_handoff)
        self.assertFalse(result.valid)
        self.assertIn("invalid_pending_owner", {item.code for item in result.diagnostics})

        pending_escalation = self.source_state_records()["pending_escalation"]
        pending_escalation["action_owner"] = "session_close_or_record"
        result = self.runtime.validate_record(pending_escalation)
        self.assertFalse(result.valid)
        self.assertIn("invalid_pending_owner", {item.code for item in result.diagnostics})

        for previous_name in ("boundary_generic_handoff_pending",):
            previous = self.record(previous_name)
            candidate = copy.deepcopy(previous)
            candidate["state_summary"] = "pending record changed but wrong owner was asserted"
            candidate["action_owner"] = "session_close_or_record"
            self.assert_rejected_preserving(
                previous,
                "preserved_state_changed",
                candidate,
                "invalid_pending_owner",
            )

    def test_handoff_phase_evidence_invariants(self) -> None:
        pending = self.record("boundary_generic_handoff_pending")
        pending["handoff_accepted_by"] = pending["handoff_offered_to"]
        result = self.runtime.validate_record(pending)
        self.assertFalse(result.valid)
        self.assertIn("invalid_handoff_phase_evidence", {item.code for item in result.diagnostics})

        previous = self.record("boundary_generic_handoff_pending")
        refused = self.record("boundary_handoff_not_completed")
        refused["handoff_offered_to"] = previous["handoff_offered_to"]
        refused["handoff_accepted_by"] = previous["handoff_offered_to"]
        self.assert_rejected_preserving(
            previous,
            "receiver_refused_or_incomplete",
            refused,
            "invalid_handoff_phase_evidence",
        )

        accepted = self.record("boundary_generic_handoff_completed")
        accepted["handoff_offered_to"] = "contradictory receiving context"
        self.assert_rejected_preserving(
            previous,
            "receiver_accepted",
            accepted,
            "handoff_identity_mismatch",
        )

        ordinary = self.record("boundary_question_waiting")
        manufactured = self.record("boundary_v3_handoff_accepted")
        self.assert_rejected_preserving(
            ordinary,
            "human_response",
            manufactured,
            "invalid_handoff_phase_evidence",
        )

    def test_retained_handoff_receiver_labels_must_agree(self) -> None:
        accepted = self.record("boundary_v3_handoff_accepted")
        accepted["handoff_offered_to"] = accepted["handoff_accepted_by"]
        self.assertTrue(self.runtime.validate_record(accepted).valid)
        terminal = self.runtime.transition(accepted, "execution_started")
        self.assertTrue(terminal.contract_accepted, terminal.to_dict())
        self.assertTrue(terminal.terminal)

        contradictory = copy.deepcopy(accepted)
        contradictory["handoff_offered_to"] = "different receiving runner"
        checked = self.runtime.validate_record(contradictory)
        self.assertFalse(checked.valid)
        self.assertIn(
            "handoff_identity_mismatch",
            {item.code for item in checked.diagnostics},
        )
        terminal = self.runtime.transition(contradictory, "execution_started")
        self.assertFalse(terminal.contract_accepted)
        self.assertFalse(terminal.terminal)
        self.assertIn(
            "invalid_authoritative_record",
            {item.code for item in terminal.diagnostics},
        )

        previous = self.record("boundary_v3_handoff_accepted")
        redirected = self.record("boundary_redirect")
        redirected["handoff_accepted_by"] = previous["handoff_accepted_by"]
        redirected["handoff_offered_to"] = "different receiving runner"
        redirected["source_authority"] = previous["source_authority"]
        self.assert_rejected_preserving(
            previous,
            "redirected",
            redirected,
            "handoff_identity_mismatch",
        )

    def test_new_handoff_retires_only_obsolete_acceptance_at_named_offer(self) -> None:
        accepted = self.record("boundary_v3_handoff_accepted")
        hidden = self.record("boundary_hidden_context")
        hidden["handoff_accepted_by"] = accepted["handoff_accepted_by"]
        hidden["source_authority"] = accepted["source_authority"]
        interrupted = self.runtime.transition(accepted, "hidden_context_detected", hidden)
        self.assertTrue(interrupted.contract_accepted, interrupted.to_dict())

        handoff_ready = self.record("boundary_handoff_offer")
        handoff_ready["handoff_accepted_by"] = accepted["handoff_accepted_by"]
        handoff_ready["source_authority"] = accepted["source_authority"]
        selected = self.runtime.transition(hidden, "human_response", handoff_ready)
        self.assertTrue(selected.contract_accepted, selected.to_dict())

        pending = self.record("boundary_generic_handoff_pending")
        offered = self.runtime.transition(handoff_ready, "handoff_offered", pending)
        self.assertTrue(offered.contract_accepted, offered.to_dict())
        self.assertTrue(offered.state_advanced)
        self.assertNotIn("handoff_accepted_by", offered.authoritative_record)
        self.assertEqual(
            offered.authoritative_record["handoff_offered_to"],
            pending["handoff_offered_to"],
        )

        cleared_early = self.record("boundary_handoff_offer")
        cleared_early["source_authority"] = accepted["source_authority"]
        self.assert_rejected_preserving(
            hidden,
            "human_response",
            cleared_early,
            "invalid_handoff_phase_evidence",
        )

        retained_pending = copy.deepcopy(pending)
        retained_pending["handoff_accepted_by"] = accepted["handoff_accepted_by"]
        self.assert_rejected_preserving(
            handoff_ready,
            "handoff_offered",
            retained_pending,
            "invalid_handoff_phase_evidence",
        )

    def test_receiver_acceptance_requires_changed_authority_disposition(self) -> None:
        previous = self.record("boundary_v3_handoff_pending")
        candidate = self.record("boundary_v3_handoff_accepted")
        candidate["source_authority"] = previous["source_authority"]
        self.assert_rejected_preserving(
            previous,
            "receiver_accepted",
            candidate,
            "unchanged_authority_disposition",
        )

    def test_exact_repeat_priority_events_reject_without_advance(self) -> None:
        for previous_name, event in (
            ("boundary_hidden_context", "hidden_context_detected"),
            ("boundary_sponsor_pressure", "pressure_detected"),
        ):
            previous = self.record(previous_name)
            with self.subTest(previous=previous_name, event=event):
                self.assert_rejected_preserving(
                    previous,
                    event,
                    copy.deepcopy(previous),
                    "unchanged_transition_record",
                )

    def test_every_accepted_nonterminal_transition_requires_changed_record(self) -> None:
        matrix = self.contract["source_state_event_matrix"]
        for state_class, previous in self.source_state_records().items():
            for event in matrix[state_class]:
                if event == "execution_started":
                    continue
                with self.subTest(state_class=state_class, event=event):
                    self.assert_rejected_preserving(
                        previous,
                        event,
                        copy.deepcopy(previous),
                        "unchanged_transition_record",
                    )

    def test_universal_rejection_authority_matrix(self) -> None:
        events = set(self.contract["events"])
        matrix = self.contract["source_state_event_matrix"]
        fallback = self.record("boundary_response_to_v4")
        for state_class, previous in self.source_state_records().items():
            for event in events - set(matrix[state_class]):
                candidate = None if event == "execution_started" else copy.deepcopy(fallback)
                with self.subTest(state_class=state_class, event=event):
                    self.assert_rejected_preserving(
                        previous,
                        event,
                        candidate,
                        "event_not_authorized",
                    )

    def test_contract_shape_accepts_reviewed_contract(self) -> None:
        self.module._validate_contract_shape(self.contract)

    def test_contract_shape_mutation_matrix(self) -> None:
        cases: list[tuple[str, dict]] = []

        missing_result = copy.deepcopy(self.contract)
        missing_result.pop("result_contract")
        cases.append(("missing_result_contract", missing_result))

        incomplete_result = copy.deepcopy(self.contract)
        incomplete_result["result_contract"].pop("development_mode_verified")
        cases.append(("incomplete_result_contract", incomplete_result))

        invalid_source_hash = copy.deepcopy(self.contract)
        invalid_source_hash["source"]["sha256"]["README.md"] = "not-a-digest"
        cases.append(("invalid_source_hash", invalid_source_hash))

        wrong_acceptance_hash = copy.deepcopy(self.contract)
        wrong_acceptance_hash["acceptance_source"]["sha256"] = "0" * 64
        cases.append(("wrong_acceptance_hash", wrong_acceptance_hash))

        wrong_acceptance_path = copy.deepcopy(self.contract)
        wrong_acceptance_path["acceptance_source"]["path"] = "elsewhere.json"
        cases.append(("wrong_acceptance_path", wrong_acceptance_path))

        duplicate_event = copy.deepcopy(self.contract)
        duplicate_event["events"].append(duplicate_event["events"][0])
        cases.append(("duplicate_event", duplicate_event))

        sixteenth_event = copy.deepcopy(self.contract)
        sixteenth_event["events"].append("unreviewed_event")
        sixteenth_event["priority_events"].append("unreviewed_event")
        sixteenth_event["source_state_event_matrix"]["ordinary_preserve"].append(
            "unreviewed_event"
        )
        sixteenth_event["transition_rules"]["unreviewed_event"] = {
            "source": "route-action-table.md#event-and-postcondition-rules",
            "previous_state": "ordinary preservation",
            "postcondition": "unreviewed extension",
        }
        cases.append(("sixteenth_event", sixteenth_event))

        incomplete_state_matrix = copy.deepcopy(self.contract)
        incomplete_state_matrix["source_state_event_matrix"].pop("pending_handoff")
        cases.append(("incomplete_state_matrix", incomplete_state_matrix))

        unknown_top_level = copy.deepcopy(self.contract)
        unknown_top_level["unreviewed_extension"] = True
        cases.append(("unknown_top_level", unknown_top_level))

        incomplete_transition_rule = copy.deepcopy(self.contract)
        incomplete_transition_rule["transition_rules"]["human_response"].pop("postcondition")
        cases.append(("incomplete_transition_rule", incomplete_transition_rule))

        missing_transition_discriminator = copy.deepcopy(self.contract)
        missing_transition_discriminator["transition_rules"]["question_asked"].pop(
            "previous_action"
        )
        cases.append(("missing_transition_discriminator", missing_transition_discriminator))

        unknown_transition_member = copy.deepcopy(self.contract)
        unknown_transition_member["transition_rules"]["human_response"][
            "unreviewed_member"
        ] = "not part of the declared variant"
        cases.append(("unknown_transition_member", unknown_transition_member))

        wrong_transition_metadata_type = copy.deepcopy(self.contract)
        wrong_transition_metadata_type["transition_rules"]["question_asked"][
            "previous_action"
        ] = 7
        cases.append(("wrong_transition_metadata_type", wrong_transition_metadata_type))

        incomplete_trace = copy.deepcopy(self.contract)
        incomplete_trace["requirement_trace"][0]["negative_tests"] = []
        cases.append(("incomplete_trace", incomplete_trace))

        duplicate_requirement = copy.deepcopy(self.contract)
        duplicate_requirement["requirement_trace"][1]["acceptance_requirement"] = (
            duplicate_requirement["requirement_trace"][0]["acceptance_requirement"]
        )
        cases.append(("duplicate_requirement", duplicate_requirement))

        numeric_trace_id = copy.deepcopy(self.contract)
        numeric_trace_id["requirement_trace"][0]["id"] = 7
        cases.append(("numeric_trace_id", numeric_trace_id))

        non_object_trace = copy.deepcopy(self.contract)
        non_object_trace["requirement_trace"][0] = 7
        cases.append(("non_object_trace", non_object_trace))

        unstructured_runtime_rule = copy.deepcopy(self.contract)
        unstructured_runtime_rule["requirement_trace"][0]["runtime_rules"] = [
            "V5Runtime.validate_record"
        ]
        cases.append(("unstructured_runtime_rule", unstructured_runtime_rule))

        incomplete_boundary = copy.deepcopy(self.contract)
        incomplete_boundary["judgment_boundary"].pop("runner_decides")
        cases.append(("incomplete_boundary", incomplete_boundary))

        numeric_boundary_item = copy.deepcopy(self.contract)
        numeric_boundary_item["judgment_boundary"]["runner_decides"] = [7]
        cases.append(("numeric_boundary_item", numeric_boundary_item))

        duplicate_boundary_item = copy.deepcopy(self.contract)
        duplicate_boundary_item["judgment_boundary"]["runner_decides"].append(
            duplicate_boundary_item["judgment_boundary"]["runner_decides"][0]
        )
        cases.append(("duplicate_boundary_item", duplicate_boundary_item))

        overlapping_fields = copy.deepcopy(self.contract)
        overlapping_fields["triggered_fields"].append(
            overlapping_fields["required_fields"][0]
        )
        cases.append(("overlapping_required_and_triggered", overlapping_fields))

        incomplete_event_partition = copy.deepcopy(self.contract)
        incomplete_event_partition["action_events"]["ask_one"] = ["redirected"]
        cases.append(("incomplete_event_partition", incomplete_event_partition))

        substituted_required_field = copy.deepcopy(self.contract)
        substituted_required_field["required_fields"][4] = "alternate_action_field"
        cases.append(("substituted_required_field", substituted_required_field))

        substituted_triggered_field = copy.deepcopy(self.contract)
        substituted_triggered_field["triggered_fields"][0] = "alternate_axis"
        cases.append(("substituted_triggered_field", substituted_triggered_field))

        added_pending_event = copy.deepcopy(self.contract)
        added_pending_event["source_state_event_matrix"]["pending_handoff"].append(
            "human_response"
        )
        cases.append(("added_pending_event", added_pending_event))

        removed_pending_event = copy.deepcopy(self.contract)
        removed_pending_event["source_state_event_matrix"]["pending_handoff"].remove(
            "user_closed"
        )
        cases.append(("removed_pending_event", removed_pending_event))

        repartitioned_priority_event = copy.deepcopy(self.contract)
        repartitioned_priority_event["priority_events"].remove("redirected")
        repartitioned_priority_event["action_events"]["preserve_only"].append(
            "redirected"
        )
        cases.append(("repartitioned_priority_event", repartitioned_priority_event))

        weakened_route_compatibility = copy.deepcopy(self.contract)
        weakened_route_compatibility["route_action_compatibility"][
            "v5_quick_guidance"
        ].remove("ask_one")
        cases.append(("weakened_route_compatibility", weakened_route_compatibility))

        weakened_owner_compatibility = copy.deepcopy(self.contract)
        weakened_owner_compatibility["action_owner_compatibility"]["preserve_only"].remove(
            "human_choice_needed"
        )
        cases.append(("weakened_owner_compatibility", weakened_owner_compatibility))

        for name, candidate in cases:
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    self.module._validate_contract_shape(candidate)

    def test_malformed_nested_contract_is_deterministic_cli_error(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            contract_path = root / "malformed-contract.json"
            record_path = root / "record.json"
            record_path.write_text(
                json.dumps(self.record("record_floor_pre_question")),
                encoding="utf-8",
            )
            malformed_cases: list[tuple[str, dict, str]] = []

            malformed_trace = copy.deepcopy(self.contract)
            malformed_trace["requirement_trace"][0] = 7
            malformed_cases.append(("trace", malformed_trace, "requirement_trace"))

            substituted_floor = copy.deepcopy(self.contract)
            substituted_floor["required_fields"][4] = "alternate_action_field"
            malformed_cases.append(("floor", substituted_floor, "closed machine interface"))

            expanded_pending = copy.deepcopy(self.contract)
            expanded_pending["source_state_event_matrix"]["pending_handoff"].append(
                "human_response"
            )
            malformed_cases.append(("pending", expanded_pending, "closed machine interface"))

            repartitioned = copy.deepcopy(self.contract)
            repartitioned["priority_events"].remove("redirected")
            repartitioned["action_events"]["preserve_only"].append("redirected")
            malformed_cases.append(("partition", repartitioned, "closed machine interface"))

            weakened_compatibility = copy.deepcopy(self.contract)
            weakened_compatibility["route_action_compatibility"][
                "v5_quick_guidance"
            ].remove("ask_one")
            malformed_cases.append(
                ("compatibility", weakened_compatibility, "closed machine interface")
            )

            for name, malformed, expected_error in malformed_cases:
                with self.subTest(name=name):
                    contract_path.write_text(json.dumps(malformed), encoding="utf-8")
                    result = subprocess.run(
                        [
                            sys.executable,
                            str(RUNTIME_PATH),
                            "--contract",
                            str(contract_path),
                            "--development-contract",
                            "validate-record",
                            str(record_path),
                        ],
                        check=False,
                        capture_output=True,
                        text=True,
                    )
                    self.assertEqual(result.returncode, 2, result.stderr)
                    self.assertEqual(result.stdout, "")
                    payload = json.loads(result.stderr)
                    self.assertIn(expected_error, payload["error"])

    def test_requirement_trace_resolves_sources_runtime_rules_and_tests(self) -> None:
        self.assert_trace_resolves(self.contract)

    def test_requirement_trace_rejects_false_resolution_and_missing_evidence(self) -> None:
        false_method = copy.deepcopy(self.contract)
        false_method["requirement_trace"][0]["runtime_rules"] = [
            "method:V5Runtime.no_such_method"
        ]
        with self.assertRaises(AssertionError):
            self.assert_trace_resolves(false_method)

        missing_source = copy.deepcopy(self.contract)
        record_floor_trace = next(
            entry
            for entry in missing_source["requirement_trace"]
            if entry["acceptance_requirement"] == "A-RECORD-FLOOR"
        )
        record_floor_trace["sources"].remove("record-floor.md#field-rules")
        with self.assertRaises(AssertionError):
            self.assert_trace_resolves(missing_source)

        missing_test = copy.deepcopy(self.contract)
        missing_test["requirement_trace"][0]["negative_tests"] = [
            "test_method_that_does_not_exist"
        ]
        with self.assertRaises(AssertionError):
            self.assert_trace_resolves(missing_test)

        for helper_name in ("record", "assert_rejected_preserving", "setUp"):
            with self.subTest(helper_name=helper_name):
                helper_as_test = copy.deepcopy(self.contract)
                helper_as_test["requirement_trace"][0]["negative_tests"] = [
                    helper_name
                ]
                with self.assertRaises(AssertionError):
                    self.assert_trace_resolves(helper_as_test)

    def test_judgment_boundary_is_explicit(self) -> None:
        checked = " ".join(self.contract["judgment_boundary"]["mechanically_checked"])
        open_judgment = " ".join(self.contract["judgment_boundary"]["runner_decides"])
        for phrase in (
            "source-state event authorization",
            "candidate-side protected lifecycle ingress",
            "non-idempotent state advancement",
            "complete nested contract shape and structural requirement trace",
        ):
            self.assertIn(phrase, checked)
        for phrase in (
            "whether pressure is live",
            "whether a named event actually occurred",
            "genuine authorized receiver",
        ):
            self.assertIn(phrase, open_judgment)


if __name__ == "__main__":
    unittest.main()
