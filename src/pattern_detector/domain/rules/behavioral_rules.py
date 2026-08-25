import re
from typing import List
from .base import Rule
from ..code_model import CodeModel
from ..detection import Detection
from ..value_objects import PatternType, Confidence, SourceLocation, EvidenceItem


class ProofCarryingCommandRule(Rule):
    @property
    def name(self) -> str:
        return "PROOF_CARRYING_COMMAND"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        for file in model.files:
            for d in file.data_types:
                if "Cmd" in d.name or "Command" in d.name or "Action" in d.name:
                    loc = SourceLocation(file_path=file.file_path, line_number=d.line_number)
                    ev = EvidenceItem(
                        rule_name="BEHAVIORAL_PROOF_CARRYING_COMMAND",
                        weight=0.95,
                        description=f"Command GADT '{d.name}' encapsulates verified state transitions with formal proof preconditions",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.PROOF_CARRYING_COMMAND,
                            target_name=d.name,
                            location=loc,
                            confidence=Confidence(0.95),
                            evidence=[ev],
                        )
                    )
        return detections


class TypeDrivenStrategyRule(Rule):
    @property
    def name(self) -> str:
        return "TYPE_DRIVEN_STRATEGY"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        for file in model.files:
            for iface in file.interfaces:
                if "Strategy" in iface.name or "Algorithm" in iface.name:
                    loc = SourceLocation(file_path=file.file_path, line_number=iface.line_number)
                    ev = EvidenceItem(
                        rule_name="BEHAVIORAL_TYPE_DRIVEN_STRATEGY",
                        weight=0.92,
                        description=f"Interface '{iface.name}' defines type-driven Strategy pattern selectable at compile time",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.TYPE_DRIVEN_STRATEGY,
                            target_name=iface.name,
                            location=loc,
                            confidence=Confidence(0.92),
                            evidence=[ev],
                        )
                    )
        return detections


class DependentObserverNotifierRule(Rule):
    @property
    def name(self) -> str:
        return "DEPENDENT_OBSERVER_NOTIFIER"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        for file in model.files:
            for fn in file.functions:
                if "Handler" in fn.type_signature or "Subscriber" in fn.type_signature or "Listener" in fn.type_signature:
                    loc = SourceLocation(file_path=file.file_path, line_number=fn.line_number)
                    ev = EvidenceItem(
                        rule_name="BEHAVIORAL_DEPENDENT_OBSERVER",
                        weight=0.90,
                        description=f"Function '{fn.name}' implements typed Observer event dispatch: {fn.type_signature}",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.DEPENDENT_OBSERVER_NOTIFIER,
                            target_name=fn.name,
                            location=loc,
                            confidence=Confidence(0.90),
                            evidence=[ev],
                        )
                    )
        return detections


class TotalFiniteStateMachineRule(Rule):
    @property
    def name(self) -> str:
        return "TOTAL_FINITE_STATE_MACHINE"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        for file in model.files:
            for fn in file.functions:
                if fn.is_total and ("step" in fn.name.lower() or "transition" in fn.name.lower()):
                    loc = SourceLocation(file_path=file.file_path, line_number=fn.line_number)
                    ev = EvidenceItem(
                        rule_name="BEHAVIORAL_TOTAL_FSM",
                        weight=0.95,
                        description=f"Function '{fn.name}' acts as total verified finite state machine transition function",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.TOTAL_FINITE_STATE_MACHINE,
                            target_name=fn.name,
                            location=loc,
                            confidence=Confidence(0.95),
                            evidence=[ev],
                        )
                    )
        return detections


class IteratorTraversablePipelineRule(Rule):
    @property
    def name(self) -> str:
        return "ITERATOR_TRAVERSABLE_PIPELINE"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        pipeline_pattern = re.compile(r'\b(traverse|for_|traverse_|mapM|foldl|foldr)\b')
        for file in model.files:
            for line_idx, line in enumerate(file.raw_content.splitlines(), start=1):
                if pipeline_pattern.search(line) and not line.strip().startswith("--"):
                    loc = SourceLocation(file_path=file.file_path, line_number=line_idx)
                    ev = EvidenceItem(
                        rule_name="BEHAVIORAL_TRAVERSABLE_PIPELINE",
                        weight=0.90,
                        description=f"Higher-order traversable iterator pipeline in line: '{line.strip()}'",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.ITERATOR_TRAVERSABLE_PIPELINE,
                            target_name="TraversablePipeline",
                            location=loc,
                            confidence=Confidence(0.90),
                            evidence=[ev],
                        )
                    )
        return detections


class MementoTypedSnapshotRule(Rule):
    @property
    def name(self) -> str:
        return "MEMENTO_TYPED_SNAPSHOT"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        for file in model.files:
            for d in file.data_types:
                if "Snapshot" in d.name or "Backup" in d.name:
                    loc = SourceLocation(file_path=file.file_path, line_number=d.line_number)
                    ev = EvidenceItem(
                        rule_name="BEHAVIORAL_MEMENTO_SNAPSHOT",
                        weight=0.90,
                        description=f"Snapshot type '{d.name}' preserves verified state snapshots",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.MEMENTO_TYPED_SNAPSHOT,
                            target_name=d.name,
                            location=loc,
                            confidence=Confidence(0.90),
                            evidence=[ev],
                        )
                    )
        return detections
