#!/usr/bin/env python3
"""Candidate V5 record validator and transition guard.

This module implements only the mechanically decidable portion of the accepted
V5 V3 specification. It does not classify natural-language content or decide
open predicates such as pressure, shaped work, or adequate evidence.
"""

from __future__ import annotations

import argparse
import copy
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Mapping


DEFAULT_CONTRACT_PATH = Path(__file__).with_name("v5_contract.json")


@dataclass(frozen=True)
class Diagnostic:
    """One deterministic contract failure."""

    code: str
    field: str
    value: Any
    rule: str
    message: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class RecordValidationResult:
    """Result of validating one raw record without normalization."""

    valid: bool
    record: dict[str, Any] | None
    raw_input: Any | None
    diagnostics: tuple[Diagnostic, ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "valid": self.valid,
            "record": copy.deepcopy(self.record),
            "raw_input": copy.deepcopy(self.raw_input),
            "diagnostics": [diagnostic.to_dict() for diagnostic in self.diagnostics],
        }


@dataclass(frozen=True)
class TransitionResult:
    """Result of attempting to consume one V5 action through a named event."""

    accepted: bool
    state_advanced: bool
    terminal: bool
    event: Any
    authoritative_record: dict[str, Any] | None
    historical_record: dict[str, Any] | None
    rejected_input: Any | None
    diagnostics: tuple[Diagnostic, ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "accepted": self.accepted,
            "state_advanced": self.state_advanced,
            "terminal": self.terminal,
            "event": self.event,
            "authoritative_record": copy.deepcopy(self.authoritative_record),
            "historical_record": copy.deepcopy(self.historical_record),
            "rejected_input": copy.deepcopy(self.rejected_input),
            "diagnostics": [diagnostic.to_dict() for diagnostic in self.diagnostics],
        }


def load_contract(path: str | Path = DEFAULT_CONTRACT_PATH) -> dict[str, Any]:
    """Load the candidate contract and reject a non-object root."""

    contract_path = Path(path)
    payload = json.loads(contract_path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError(f"contract root must be an object: {contract_path}")
    return payload


class V5Runtime:
    """Validate V5 records and declared event transitions."""

    def __init__(self, contract: Mapping[str, Any] | None = None) -> None:
        self.contract = dict(contract) if contract is not None else load_contract()
        self.required_fields = tuple(self.contract["required_fields"])
        self.triggered_fields = tuple(self.contract["triggered_fields"])
        self.allowed_fields = frozenset(self.required_fields + self.triggered_fields)
        self.routes = frozenset(self.contract["routes"])
        self.actions = frozenset(self.contract["actions"])
        self.owners = frozenset(self.contract["owners"])
        self.foreground_axes = frozenset(self.contract["foreground_axes"])
        self.route_action = {
            route: frozenset(actions)
            for route, actions in self.contract["route_action_compatibility"].items()
        }
        self.action_owner = {
            action: frozenset(owners)
            for action, owners in self.contract["action_owner_compatibility"].items()
        }
        self.events = frozenset(self.contract["events"])
        self.priority_events = frozenset(self.contract["priority_events"])
        self.action_events = {
            action: frozenset(events)
            for action, events in self.contract["action_events"].items()
        }

    @staticmethod
    def _diagnostic(
        code: str,
        field: str,
        value: Any,
        rule: str,
        message: str,
    ) -> Diagnostic:
        return Diagnostic(code=code, field=field, value=value, rule=rule, message=message)

    def validate_record(self, raw_record: Any) -> RecordValidationResult:
        """Validate one record exactly as supplied; never coerce or default."""

        diagnostics: list[Diagnostic] = []
        if not isinstance(raw_record, dict):
            diagnostics.append(
                self._diagnostic(
                    "invalid_record_type",
                    "$",
                    raw_record,
                    "record root must be a JSON object",
                    "V5 record was rejected because its root is not an object.",
                )
            )
            return RecordValidationResult(False, None, copy.deepcopy(raw_record), tuple(diagnostics))

        unknown_fields = sorted(set(raw_record) - self.allowed_fields)
        for field in unknown_fields:
            diagnostics.append(
                self._diagnostic(
                    "unknown_field",
                    field,
                    raw_record[field],
                    "unknown top-level fields are rejected",
                    f"Unknown top-level field: {field}.",
                )
            )

        for field in self.required_fields:
            if field not in raw_record:
                diagnostics.append(
                    self._diagnostic(
                        "missing_field",
                        field,
                        None,
                        "globally required field must be present",
                        f"Missing globally required field: {field}.",
                    )
                )

        for field in self.required_fields + self.triggered_fields:
            if field not in raw_record:
                continue
            value = raw_record[field]
            if not isinstance(value, str):
                diagnostics.append(
                    self._diagnostic(
                        "invalid_field_type",
                        field,
                        value,
                        "present values must be strings",
                        f"Field {field} must be a string; no coercion was applied.",
                    )
                )
            elif not value.strip():
                diagnostics.append(
                    self._diagnostic(
                        "empty_field",
                        field,
                        value,
                        "present values must be non-empty strings",
                        f"Field {field} must not be empty.",
                    )
                )

        self._check_enum(raw_record, "execution_route", self.routes, "closed route enum", diagnostics)
        self._check_enum(
            raw_record,
            "next_allowed_action",
            self.actions,
            "closed next action enum",
            diagnostics,
        )
        self._check_enum(raw_record, "action_owner", self.owners, "closed action owner enum", diagnostics)
        self._check_enum(
            raw_record,
            "foreground_axis",
            self.foreground_axes,
            "closed foreground axis enum",
            diagnostics,
            optional=True,
        )

        route = raw_record.get("execution_route")
        action = raw_record.get("next_allowed_action")
        owner = raw_record.get("action_owner")

        route_is_declared = isinstance(route, str) and route in self.routes
        action_is_declared = isinstance(action, str) and action in self.actions
        owner_is_declared = isinstance(owner, str) and owner in self.owners

        if route_is_declared and action_is_declared and action not in self.route_action[route]:
            diagnostics.append(
                self._diagnostic(
                    "incompatible_route_action",
                    "next_allowed_action",
                    action,
                    f"{route} permits only {sorted(self.route_action[route])}",
                    f"Action {action} is not compatible with route {route}.",
                )
            )

        if action_is_declared and owner_is_declared and owner not in self.action_owner[action]:
            diagnostics.append(
                self._diagnostic(
                    "incompatible_action_owner",
                    "action_owner",
                    owner,
                    f"{action} permits only {sorted(self.action_owner[action])}",
                    f"Owner {owner} is not compatible with action {action}.",
                )
            )

        if diagnostics:
            return RecordValidationResult(False, None, copy.deepcopy(raw_record), tuple(diagnostics))
        return RecordValidationResult(True, copy.deepcopy(raw_record), None, ())

    def _check_enum(
        self,
        record: Mapping[str, Any],
        field: str,
        allowed: frozenset[str],
        rule: str,
        diagnostics: list[Diagnostic],
        *,
        optional: bool = False,
    ) -> None:
        if field not in record:
            return
        value = record[field]
        if not isinstance(value, str) or not value.strip():
            return
        if value not in allowed:
            diagnostics.append(
                self._diagnostic(
                    "invalid_enum",
                    field,
                    value,
                    rule,
                    f"Field {field} contains an undeclared value: {value}.",
                )
            )

    def transition(
        self,
        last_valid_record: Any,
        event: Any,
        candidate_record: Any | None = None,
    ) -> TransitionResult:
        """Attempt one named transition without mutating the supplied records."""

        previous_check = self.validate_record(last_valid_record)
        if not previous_check.valid:
            diagnostics = (
                self._diagnostic(
                    "invalid_authoritative_record",
                    "$previous",
                    last_valid_record,
                    "last valid record must itself conform",
                    "Transition cannot run because the supplied authoritative record is invalid.",
                ),
                *previous_check.diagnostics,
            )
            return TransitionResult(False, False, False, event, None, None, copy.deepcopy(candidate_record), diagnostics)

        previous = previous_check.record
        assert previous is not None

        if not isinstance(event, str) or not event.strip():
            return self._reject_transition(
                previous,
                event,
                candidate_record,
                self._diagnostic(
                    "invalid_event_type",
                    "$event",
                    event,
                    "event must be a non-empty string",
                    "Transition event must be a non-empty string.",
                ),
            )
        if event not in self.events:
            return self._reject_transition(
                previous,
                event,
                candidate_record,
                self._diagnostic(
                    "unknown_event",
                    "$event",
                    event,
                    "event must be declared by the candidate contract",
                    f"Unknown V5 transition event: {event}.",
                ),
            )

        if event == "execution_started":
            return self._execution_started(previous, event, candidate_record)

        candidate_check = self.validate_record(candidate_record)
        if not candidate_check.valid:
            diagnostics = candidate_check.diagnostics
            if candidate_record is None:
                diagnostics = (
                    self._diagnostic(
                        "missing_candidate_record",
                        "$candidate",
                        None,
                        "non-terminal transitions require a candidate record",
                        "This event requires a candidate V5 record.",
                    ),
                )
            return TransitionResult(
                False,
                False,
                False,
                event,
                copy.deepcopy(previous),
                None,
                copy.deepcopy(candidate_record),
                diagnostics,
            )

        candidate = candidate_check.record
        assert candidate is not None

        if event in self.priority_events:
            postcondition_diagnostics = self._check_priority_event(event, previous, candidate)
        else:
            allowed_events = self.action_events[previous["next_allowed_action"]]
            if event not in allowed_events:
                return self._reject_transition(
                    previous,
                    event,
                    candidate,
                    self._diagnostic(
                        "event_not_authorized",
                        "$event",
                        event,
                        f"{previous['next_allowed_action']} permits only {sorted(allowed_events)}",
                        f"Event {event} cannot consume action {previous['next_allowed_action']}.",
                    ),
                )
            postcondition_diagnostics = self._check_action_event(event, previous, candidate)

        if postcondition_diagnostics:
            return TransitionResult(
                False,
                False,
                False,
                event,
                copy.deepcopy(previous),
                None,
                copy.deepcopy(candidate),
                tuple(postcondition_diagnostics),
            )

        return TransitionResult(True, True, False, event, copy.deepcopy(candidate), None, None, ())

    def _execution_started(
        self,
        previous: dict[str, Any],
        event: str,
        candidate_record: Any | None,
    ) -> TransitionResult:
        diagnostics: list[Diagnostic] = []
        if previous["next_allowed_action"] != "enter_execution":
            diagnostics.append(
                self._diagnostic(
                    "event_not_authorized",
                    "$event",
                    event,
                    "execution_started consumes only enter_execution",
                    "Execution cannot start from the current V5 action.",
                )
            )
        if previous["execution_route"] not in {"v3_full_basin", "v4_elegant_continuation"}:
            diagnostics.append(
                self._diagnostic(
                    "invalid_execution_route",
                    "execution_route",
                    previous["execution_route"],
                    "enter_execution is terminal only for V3 or V4 routes",
                    "Execution exit requires the selected V3 or V4 route.",
                )
            )
        if candidate_record is not None:
            diagnostics.append(
                self._diagnostic(
                    "v5_candidate_after_execution",
                    "$candidate",
                    candidate_record,
                    "enter_execution is terminal for V5",
                    "No further V5 record is allowed after execution starts.",
                )
            )
        if diagnostics:
            return TransitionResult(
                False,
                False,
                False,
                event,
                copy.deepcopy(previous),
                None,
                copy.deepcopy(candidate_record),
                tuple(diagnostics),
            )
        return TransitionResult(True, True, True, event, None, copy.deepcopy(previous), None, ())

    def _check_priority_event(
        self,
        event: str,
        previous: dict[str, Any],
        candidate: dict[str, Any],
    ) -> list[Diagnostic]:
        if event == "user_closed":
            return self._expect(
                candidate,
                {"execution_route": "closed", "next_allowed_action": "closed", "action_owner": "session_close_or_record"},
                "explicit closure overrides forward motion",
            )
        if event == "pressure_detected":
            return self._expect(
                candidate,
                {
                    "execution_route": "escalation_review",
                    "next_allowed_action": "escalate",
                    "action_owner": "runner_will_act",
                },
                "pressure exits light continuation for escalation review",
            )
        if event == "hidden_context_detected":
            return self._expect(
                candidate,
                {
                    "execution_route": "parked",
                    "next_allowed_action": "preserve_only",
                    "action_owner": "waiting_for_human_content",
                },
                "hidden context blocks reconstruction and preserves state",
            )
        if event == "redirected":
            diagnostics: list[Diagnostic] = []
            for field in ("redirected_from", "redirected_to"):
                if field not in candidate:
                    diagnostics.append(
                        self._diagnostic(
                            "missing_event_evidence",
                            field,
                            None,
                            "redirected records identify both old and new scope",
                            f"Redirect event requires {field}.",
                        )
                    )
            return diagnostics
        raise AssertionError(f"unhandled priority event: {event}")

    def _check_action_event(
        self,
        event: str,
        previous: dict[str, Any],
        candidate: dict[str, Any],
    ) -> list[Diagnostic]:
        if event == "question_asked":
            return self._expect(
                candidate,
                {
                    "execution_route": previous["execution_route"],
                    "next_allowed_action": "preserve_only",
                    "action_owner": "waiting_for_human_content",
                },
                "ask_one is consumed and waits on the same route",
            )
        if event == "light_step_completed":
            return self._require_changed_record(
                previous,
                candidate,
                "continue_light is consumed through a fresh record after re-evaluation",
            )
        if event == "handoff_offered":
            diagnostics = self._expect(
                candidate,
                {
                    "execution_route": previous["execution_route"],
                    "next_allowed_action": "preserve_only",
                    "action_owner": "waiting_for_human_content",
                },
                "handoff_only is consumed before waiting for acceptance",
            )
            if "handoff_offered_to" not in candidate:
                diagnostics.append(
                    self._diagnostic(
                        "missing_event_evidence",
                        "handoff_offered_to",
                        None,
                        "a handoff offer names the proposed receiver",
                        "Handoff offer requires handoff_offered_to.",
                    )
                )
            return diagnostics
        if event == "escalation_started":
            diagnostics = self._expect(
                candidate,
                {
                    "execution_route": "escalation_review",
                    "next_allowed_action": "preserve_only",
                },
                "escalate is consumed before waiting for a decision",
            )
            if candidate["action_owner"] not in {"waiting_for_human_content", "human_choice_needed"}:
                diagnostics.append(
                    self._diagnostic(
                        "invalid_event_postcondition",
                        "action_owner",
                        candidate["action_owner"],
                        "pending escalation names a human response or choice owner",
                        "Escalation waiting state has an incompatible action owner.",
                    )
                )
            return diagnostics
        if event == "human_response":
            if previous["action_owner"] not in {"waiting_for_human_content", "human_choice_needed"}:
                return [
                    self._diagnostic(
                        "invalid_release_source",
                        "action_owner",
                        previous["action_owner"],
                        "human_response releases a human-owned preserve state",
                        "The previous state was not waiting on human content or choice.",
                    )
                ]
            return self._require_changed_record(
                previous,
                candidate,
                "human response triggers re-evaluation and a fresh record",
            )
        if event == "receiver_accepted":
            return self._check_receiver_accepted(previous, candidate)
        if event == "receiver_refused_or_incomplete":
            return self._check_receiver_refused(previous, candidate)
        if event == "escalation_resolved":
            diagnostics: list[Diagnostic] = []
            if previous["execution_route"] != "escalation_review":
                diagnostics.append(
                    self._diagnostic(
                        "invalid_release_source",
                        "execution_route",
                        previous["execution_route"],
                        "escalation_resolved releases only escalation_review",
                        "The previous record is not a pending escalation review.",
                    )
                )
            if "escalation_decision_source" not in candidate:
                diagnostics.append(
                    self._diagnostic(
                        "missing_event_evidence",
                        "escalation_decision_source",
                        None,
                        "escalation release records its authorized or qualified source",
                        "Escalation release requires a decision source.",
                    )
                )
            if candidate["execution_route"] == "escalation_review":
                diagnostics.append(
                    self._diagnostic(
                        "invalid_event_postcondition",
                        "execution_route",
                        candidate["execution_route"],
                        "resolved escalation selects a resulting route",
                        "Escalation resolution must leave escalation_review.",
                    )
                )
            return diagnostics
        if event == "preserved_state_changed":
            diagnostics = self._expect(
                candidate,
                {
                    "execution_route": previous["execution_route"],
                    "next_allowed_action": "preserve_only",
                },
                "re-recorded preservation does not advance route or action",
            )
            if candidate == previous:
                diagnostics.append(
                    self._diagnostic(
                        "unchanged_preserved_record",
                        "$candidate",
                        candidate,
                        "preserve_only is re-recorded only when preserved state, owner, or release conditions change",
                        "The replacement preserve record is byte-for-byte unchanged.",
                    )
                )
            return diagnostics
        if event == "explicit_reopen":
            if candidate["execution_route"] == "closed":
                return [
                    self._diagnostic(
                        "invalid_event_postcondition",
                        "execution_route",
                        "closed",
                        "explicit reopening creates a new non-closed record",
                        "The reopened record must select a fresh route.",
                    )
                ]
            return []
        raise AssertionError(f"unhandled action event: {event}")

    def _check_receiver_accepted(
        self,
        previous: dict[str, Any],
        candidate: dict[str, Any],
    ) -> list[Diagnostic]:
        diagnostics: list[Diagnostic] = []
        if previous["execution_route"] not in {
            "v3_full_basin",
            "v4_elegant_continuation",
            "handoff_only",
        } or "handoff_offered_to" not in previous:
            diagnostics.append(
                self._diagnostic(
                    "invalid_release_source",
                    "execution_route",
                    previous["execution_route"],
                    "receiver acceptance releases a recorded pending handoff",
                    "The previous record is not a handoff offer awaiting acceptance.",
                )
            )
        if "handoff_accepted_by" not in candidate:
            diagnostics.append(
                self._diagnostic(
                    "missing_event_evidence",
                    "handoff_accepted_by",
                    None,
                    "accepted handoff names the receiver",
                    "Receiver acceptance requires handoff_accepted_by.",
                )
            )
        if previous["execution_route"] in {"v3_full_basin", "v4_elegant_continuation"}:
            diagnostics.extend(
                self._expect(
                    candidate,
                    {
                        "execution_route": previous["execution_route"],
                        "next_allowed_action": "enter_execution",
                        "action_owner": "runner_will_act",
                    },
                    "accepted V3/V4 handoff authorizes execution entry",
                )
            )
        elif previous["execution_route"] == "handoff_only":
            diagnostics.extend(
                self._expect(
                    candidate,
                    {
                        "execution_route": "closed",
                        "next_allowed_action": "closed",
                        "action_owner": "session_close_or_record",
                    },
                    "completed generic handoff closes the source V5 session",
                )
            )
        return diagnostics

    def _check_receiver_refused(
        self,
        previous: dict[str, Any],
        candidate: dict[str, Any],
    ) -> list[Diagnostic]:
        diagnostics: list[Diagnostic] = []
        if previous["execution_route"] not in {
            "v3_full_basin",
            "v4_elegant_continuation",
            "handoff_only",
        } or "handoff_offered_to" not in previous:
            diagnostics.append(
                self._diagnostic(
                    "invalid_release_source",
                    "execution_route",
                    previous["execution_route"],
                    "refusal or incompleteness applies to a recorded handoff offer",
                    "The previous record is not a handoff offer awaiting acceptance.",
                )
            )
        diagnostics.extend(
            self._expect(
                candidate,
                {
                    "execution_route": "parked",
                    "next_allowed_action": "preserve_only",
                    "action_owner": "human_choice_needed",
                },
                "refused or incomplete handoff parks the authoritative source state",
            )
        )
        if "source_authority" not in candidate:
            diagnostics.append(
                self._diagnostic(
                    "missing_event_evidence",
                    "source_authority",
                    None,
                    "failed handoff records continuing source authority",
                    "Refused or incomplete handoff requires source_authority.",
                )
            )
        return diagnostics

    def _expect(
        self,
        candidate: Mapping[str, Any],
        expected: Mapping[str, str],
        rule: str,
    ) -> list[Diagnostic]:
        diagnostics: list[Diagnostic] = []
        for field, expected_value in expected.items():
            actual = candidate.get(field)
            if actual != expected_value:
                diagnostics.append(
                    self._diagnostic(
                        "invalid_event_postcondition",
                        field,
                        actual,
                        f"{rule}; expected {expected_value}",
                        f"Event postcondition requires {field}={expected_value}.",
                    )
                )
        return diagnostics

    def _require_changed_record(
        self,
        previous: Mapping[str, Any],
        candidate: Mapping[str, Any],
        rule: str,
    ) -> list[Diagnostic]:
        if candidate != previous:
            return []
        return [
            self._diagnostic(
                "unchanged_consumed_record",
                "$candidate",
                candidate,
                rule,
                "A consumed action or release event requires a changed fresh record.",
            )
        ]

    def _reject_transition(
        self,
        previous: dict[str, Any],
        event: Any,
        candidate_record: Any,
        diagnostic: Diagnostic,
    ) -> TransitionResult:
        return TransitionResult(
            False,
            False,
            False,
            event,
            copy.deepcopy(previous),
            None,
            copy.deepcopy(candidate_record),
            (diagnostic,),
        )


def _read_json(path: str | Path) -> Any:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Validate V5 records and declared transitions without choosing routes."
    )
    parser.add_argument("--contract", default=str(DEFAULT_CONTRACT_PATH), help="V5 contract JSON path")
    subparsers = parser.add_subparsers(dest="command", required=True)

    validate_parser = subparsers.add_parser("validate-record", help="validate one JSON record")
    validate_parser.add_argument("record", help="record JSON path")

    transition_parser = subparsers.add_parser("transition", help="check one event transition")
    transition_parser.add_argument("last_valid_record", help="authoritative record JSON path")
    transition_parser.add_argument("--event", required=True, help="declared event name")
    transition_parser.add_argument("--candidate", help="candidate record JSON path; omit for execution_started")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    try:
        runtime = V5Runtime(load_contract(args.contract))
        if args.command == "validate-record":
            result = runtime.validate_record(_read_json(args.record))
            print(json.dumps(result.to_dict(), indent=2, sort_keys=True))
            return 0 if result.valid else 1

        candidate = _read_json(args.candidate) if args.candidate else None
        result = runtime.transition(_read_json(args.last_valid_record), args.event, candidate)
        print(json.dumps(result.to_dict(), indent=2, sort_keys=True))
        return 0 if result.accepted else 1
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        print(json.dumps({"error": str(exc)}, indent=2, sort_keys=True), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
