#!/usr/bin/env python3
"""Candidate V5 record validator and transition guard.

This module implements only the mechanically decidable portion of the accepted
V5 V3 specification. It does not classify natural-language content or decide
open predicates such as pressure, shaped work, or adequate evidence.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Mapping


DEFAULT_CONTRACT_PATH = Path(__file__).with_name("v5_contract.json")
EXPECTED_CONTRACT_SHA256 = "bfa8710b9b16575c57e558272e2853d51e66977d71f378e3b4526f4453323c9b"


def _reject_non_finite_json(token: str) -> None:
    raise ValueError(f"non-finite JSON constant is not allowed: {token}")


def _strict_json_loads(payload: str) -> Any:
    return json.loads(payload, parse_constant=_reject_non_finite_json)


def _contract_digest(contract: Mapping[str, Any]) -> str:
    canonical = json.dumps(
        contract,
        allow_nan=False,
        ensure_ascii=False,
        separators=(",", ":"),
        sort_keys=True,
    ).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


@dataclass(frozen=True)
class ContractIdentity:
    """Reviewed contract identity carried by every machine result."""

    contract_id: str
    sha256: str
    verified: bool
    mode: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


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
    contract_identity: ContractIdentity

    def to_dict(self) -> dict[str, Any]:
        return {
            "valid": self.valid,
            "record": copy.deepcopy(self.record),
            "raw_input": copy.deepcopy(self.raw_input),
            "diagnostics": [diagnostic.to_dict() for diagnostic in self.diagnostics],
            "contract_identity": self.contract_identity.to_dict(),
        }


@dataclass(frozen=True)
class TransitionResult:
    """Result of attempting to consume one V5 action through a named event."""

    contract_accepted: bool
    state_advanced: bool
    terminal: bool
    event: Any
    authoritative_record: dict[str, Any] | None
    historical_record: dict[str, Any] | None
    rejected_input: Any | None
    diagnostics: tuple[Diagnostic, ...]
    contract_identity: ContractIdentity

    def to_dict(self) -> dict[str, Any]:
        return {
            "contract_accepted": self.contract_accepted,
            "event_assertion_verified": False,
            "state_advanced": self.state_advanced,
            "terminal": self.terminal,
            "event": self.event,
            "authoritative_record": copy.deepcopy(self.authoritative_record),
            "historical_record": copy.deepcopy(self.historical_record),
            "rejected_input": copy.deepcopy(self.rejected_input),
            "diagnostics": [diagnostic.to_dict() for diagnostic in self.diagnostics],
            "contract_identity": self.contract_identity.to_dict(),
        }


def load_contract(path: str | Path = DEFAULT_CONTRACT_PATH) -> dict[str, Any]:
    """Strictly load the candidate contract and reject a non-object root."""

    contract_path = Path(path)
    payload = _strict_json_loads(contract_path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError(f"contract root must be an object: {contract_path}")
    return payload


def _validate_contract_shape(contract: Mapping[str, Any]) -> None:
    required_keys = {
        "contract_id",
        "contract_version",
        "source",
        "required_fields",
        "triggered_fields",
        "routes",
        "actions",
        "owners",
        "foreground_axes",
        "route_action_compatibility",
        "action_owner_compatibility",
        "events",
        "priority_events",
        "action_events",
        "protected_state_event_matrix",
        "transition_rules",
        "requirement_trace",
        "judgment_boundary",
    }
    missing = sorted(required_keys - set(contract))
    if missing:
        raise ValueError(f"contract is missing required keys: {missing}")

    routes = contract["routes"]
    actions = contract["actions"]
    events = contract["events"]
    if not all(isinstance(values, list) for values in (routes, actions, events)):
        raise ValueError("contract routes, actions, and events must be arrays")
    if set(contract["route_action_compatibility"]) != set(routes):
        raise ValueError("route_action_compatibility must cover every declared route exactly")
    if set(contract["action_owner_compatibility"]) != set(actions):
        raise ValueError("action_owner_compatibility must cover every declared action exactly")
    if set(contract["action_events"]) != set(actions):
        raise ValueError("action_events must cover every declared action exactly")
    if set(contract["transition_rules"]) != set(events):
        raise ValueError("transition_rules must cover every declared event exactly")
    if not set(contract["priority_events"]).issubset(events):
        raise ValueError("priority_events must be declared events")
    action_events = {
        event for declared in contract["action_events"].values() for event in declared
    }
    if not action_events.issubset(events):
        raise ValueError("action_events contains an undeclared event")
    trace_ids = [entry.get("id") for entry in contract["requirement_trace"]]
    if not trace_ids or len(trace_ids) != len(set(trace_ids)) or not all(trace_ids):
        raise ValueError("requirement_trace must contain unique non-empty ids")


class V5Runtime:
    """Validate V5 records and declared event transitions."""

    def __init__(
        self,
        contract: Mapping[str, Any] | None = None,
        *,
        verify_contract: bool = True,
    ) -> None:
        self.contract = copy.deepcopy(dict(contract)) if contract is not None else load_contract()
        _validate_contract_shape(self.contract)
        digest = _contract_digest(self.contract)
        verified = digest == EXPECTED_CONTRACT_SHA256
        if verify_contract and not verified:
            raise ValueError(
                "contract does not match the reviewed conformance identity; "
                "use explicit development-contract mode for local experiments"
            )
        self.contract_identity = ContractIdentity(
            contract_id=self.contract["contract_id"],
            sha256=digest,
            verified=verified,
            mode="conformance" if verify_contract else "development",
        )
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
        self.protected_state_events = {
            state: frozenset(events)
            for state, events in self.contract["protected_state_event_matrix"].items()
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
            return RecordValidationResult(
                False,
                None,
                copy.deepcopy(raw_record),
                tuple(diagnostics),
                self.contract_identity,
            )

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
            elif value == "":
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
            return RecordValidationResult(
                False,
                None,
                copy.deepcopy(raw_record),
                tuple(diagnostics),
                self.contract_identity,
            )
        return RecordValidationResult(
            True,
            copy.deepcopy(raw_record),
            None,
            (),
            self.contract_identity,
        )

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
        if not isinstance(value, str) or value == "":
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
            return TransitionResult(
                False,
                False,
                False,
                event,
                None,
                None,
                copy.deepcopy(candidate_record),
                diagnostics,
                self.contract_identity,
            )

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

        allowed_events = self._authorized_events(previous)
        if event not in allowed_events:
            return self._reject_transition(
                previous,
                event,
                candidate_record,
                self._diagnostic(
                    "event_not_authorized",
                    "$event",
                    event,
                    f"the authoritative state permits only {sorted(allowed_events)}",
                    f"Event {event} cannot release or consume the authoritative state.",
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
                self.contract_identity,
            )

        candidate = candidate_check.record
        assert candidate is not None

        if event in self.priority_events:
            postcondition_diagnostics = self._check_priority_event(event, previous, candidate)
        else:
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
                self.contract_identity,
            )

        return TransitionResult(
            True,
            True,
            False,
            event,
            copy.deepcopy(candidate),
            None,
            None,
            (),
            self.contract_identity,
        )

    @staticmethod
    def _is_pending_handoff(record: Mapping[str, Any]) -> bool:
        return (
            record.get("next_allowed_action") == "preserve_only"
            and record.get("execution_route")
            in {"v3_full_basin", "v4_elegant_continuation", "handoff_only"}
            and "handoff_offered_to" in record
        )

    @staticmethod
    def _is_pending_escalation(record: Mapping[str, Any]) -> bool:
        return (
            record.get("execution_route") == "escalation_review"
            and record.get("next_allowed_action") == "preserve_only"
        )

    def _authorized_events(self, previous: Mapping[str, Any]) -> frozenset[str]:
        if (
            previous["execution_route"] == "closed"
            and previous["next_allowed_action"] == "closed"
        ):
            return self.protected_state_events["closed"]
        if self._is_pending_handoff(previous):
            return self.protected_state_events["pending_handoff"]
        if self._is_pending_escalation(previous):
            return self.protected_state_events["pending_escalation"]
        if previous["next_allowed_action"] == "preserve_only":
            return self.protected_state_events["ordinary_preserve"] | self.priority_events
        return self.action_events[previous["next_allowed_action"]] | self.priority_events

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
                self.contract_identity,
            )
        return TransitionResult(
            True,
            True,
            True,
            event,
            None,
            copy.deepcopy(previous),
            None,
            (),
            self.contract_identity,
        )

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
            diagnostics = self._require_changed_record(
                previous,
                candidate,
                "redirect releases the prior state through a fresh conforming record",
            )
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
            if self._is_pending_handoff(previous):
                diagnostics.extend(self._require_handoff_continuity(previous, candidate))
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
                },
                "handoff_only is consumed before waiting for acceptance",
            )
            if candidate["action_owner"] not in {
                "waiting_for_human_content",
                "human_choice_needed",
            }:
                diagnostics.append(
                    self._diagnostic(
                        "invalid_event_postcondition",
                        "action_owner",
                        candidate["action_owner"],
                        "pending handoff uses a human-content or human-choice owner",
                        "Handoff waiting state has an incompatible action owner.",
                    )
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
            if "source_authority" not in candidate:
                diagnostics.append(
                    self._diagnostic(
                        "missing_event_evidence",
                        "source_authority",
                        None,
                        "pending handoff records continuing source authority",
                        "Handoff offer requires source_authority in the pending record.",
                    )
                )
            if (
                "handoff_offered_to" in previous
                and candidate.get("handoff_offered_to") != previous["handoff_offered_to"]
            ):
                diagnostics.append(
                    self._diagnostic(
                        "handoff_identity_mismatch",
                        "handoff_offered_to",
                        candidate.get("handoff_offered_to"),
                        "the pending record retains the receiver named by the offer",
                        "Pending handoff receiver label does not match the offered receiver.",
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
            diagnostics = self._require_changed_record(
                previous,
                candidate,
                "human response triggers re-evaluation and a fresh record",
            )
            if (
                candidate["next_allowed_action"] == "ask_one"
                and candidate["state_summary"] == previous["state_summary"]
            ):
                diagnostics.append(
                    self._diagnostic(
                        "missing_new_question_reason",
                        "state_summary",
                        candidate["state_summary"],
                        "renewed ask_one records a new bounded reason in state_summary",
                        "A renewed question cannot reuse the previous state_summary reason.",
                    )
                )
            return diagnostics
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
            if self._is_pending_handoff(previous):
                diagnostics.extend(self._require_handoff_continuity(previous, candidate))
            return diagnostics
        if event == "explicit_reopen":
            diagnostics = self._require_changed_record(
                previous,
                candidate,
                "explicit reopening creates a fresh record after precedence re-evaluation",
            )
            if candidate["execution_route"] == "closed":
                diagnostics.append(
                    self._diagnostic(
                        "invalid_event_postcondition",
                        "execution_route",
                        "closed",
                        "explicit reopening creates a new non-closed record",
                        "The reopened record must select a fresh route.",
                    )
                )
            return diagnostics
        raise AssertionError(f"unhandled action event: {event}")

    def _check_receiver_accepted(
        self,
        previous: dict[str, Any],
        candidate: dict[str, Any],
    ) -> list[Diagnostic]:
        diagnostics: list[Diagnostic] = []
        if not self._is_pending_handoff(previous):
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
        elif candidate["handoff_accepted_by"] != previous.get("handoff_offered_to"):
            diagnostics.append(
                self._diagnostic(
                    "handoff_identity_mismatch",
                    "handoff_accepted_by",
                    candidate["handoff_accepted_by"],
                    "the declared accepter label equals the receiver label on the pending offer",
                    "Declared accepting receiver does not match the offered receiver label.",
                )
            )
        if "source_authority" not in candidate:
            diagnostics.append(
                self._diagnostic(
                    "missing_event_evidence",
                    "source_authority",
                    None,
                    "accepted handoff records the source-to-receiver authority disposition",
                    "Receiver acceptance requires source_authority.",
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
        if not self._is_pending_handoff(previous):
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
        if "handoff_offered_to" not in candidate:
            diagnostics.append(
                self._diagnostic(
                    "missing_event_evidence",
                    "handoff_offered_to",
                    None,
                    "failed handoff retains the receiver named by the pending offer",
                    "Refused or incomplete handoff requires handoff_offered_to.",
                )
            )
        elif candidate["handoff_offered_to"] != previous.get("handoff_offered_to"):
            diagnostics.append(
                self._diagnostic(
                    "handoff_identity_mismatch",
                    "handoff_offered_to",
                    candidate["handoff_offered_to"],
                    "failed handoff retains the exact receiver label from the pending offer",
                    "Failed handoff receiver label does not match the pending offer.",
                )
            )
        return diagnostics

    def _require_handoff_continuity(
        self,
        previous: Mapping[str, Any],
        candidate: Mapping[str, Any],
    ) -> list[Diagnostic]:
        diagnostics: list[Diagnostic] = []
        if candidate.get("handoff_offered_to") != previous.get("handoff_offered_to"):
            diagnostics.append(
                self._diagnostic(
                    "handoff_identity_mismatch",
                    "handoff_offered_to",
                    candidate.get("handoff_offered_to"),
                    "pending handoff preservation retains the offered receiver label",
                    "Pending handoff lost or changed its offered receiver label.",
                )
            )
        if "source_authority" not in candidate:
            diagnostics.append(
                self._diagnostic(
                    "missing_event_evidence",
                    "source_authority",
                    None,
                    "pending handoff preservation records continuing source authority",
                    "Pending handoff requires source_authority.",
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
            self.contract_identity,
        )


def _read_json(path: str | Path) -> Any:
    return _strict_json_loads(Path(path).read_text(encoding="utf-8"))


def _emit_json(payload: Mapping[str, Any], *, stream: Any = sys.stdout) -> None:
    print(
        json.dumps(payload, allow_nan=False, indent=2, sort_keys=True),
        file=stream,
    )


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Validate V5 records and declared transitions without choosing routes."
    )
    parser.add_argument("--contract", default=str(DEFAULT_CONTRACT_PATH), help="V5 contract JSON path")
    parser.add_argument(
        "--development-contract",
        action="store_true",
        help=(
            "explicitly allow an unreviewed contract; results are marked development "
            "and cannot claim reviewed V3 conformance"
        ),
    )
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
        runtime = V5Runtime(
            load_contract(args.contract),
            verify_contract=not args.development_contract,
        )
        if args.command == "validate-record":
            result = runtime.validate_record(_read_json(args.record))
            _emit_json(result.to_dict())
            return 0 if result.valid else 1

        candidate = _read_json(args.candidate) if args.candidate else None
        result = runtime.transition(_read_json(args.last_valid_record), args.event, candidate)
        _emit_json(result.to_dict())
        return 0 if result.contract_accepted else 1
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        try:
            _emit_json({"error": str(exc)}, stream=sys.stderr)
        except ValueError:
            print('{"error": "non-serializable input or result"}', file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
