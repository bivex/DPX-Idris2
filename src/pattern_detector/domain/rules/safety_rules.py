import re
from typing import List
from .base import Rule
from ..code_model import CodeModel
from ..detection import Detection
from ..value_objects import PatternType, Confidence, SourceLocation, EvidenceItem


class UnsafeBelieveMeHazardRule(Rule):
    @property
    def name(self) -> str:
        return "UNSAFE_BELIEVE_ME_HAZARD"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        believe_pattern = re.compile(r'\b(believe_me|idris_crash)\b')
        for file in model.files:
            for line_idx, line in enumerate(file.raw_content.splitlines(), start=1):
                if believe_pattern.search(line) and not line.strip().startswith("--"):
                    loc = SourceLocation(file_path=file.file_path, line_number=line_idx)
                    ev = EvidenceItem(
                        rule_name="HAZARD_UNSAFE_BELIEVE_ME",
                        weight=0.95,
                        description=f"Use of 'believe_me' / 'idris_crash' bypasses type checker verification, risking runtime segfaults: '{line.strip()}'",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.UNSAFE_BELIEVE_ME_HAZARD,
                            target_name="believe_me",
                            location=loc,
                            confidence=Confidence(0.95),
                            evidence=[ev],
                        )
                    )
        return detections


class PartialFunctionHazardRule(Rule):
    @property
    def name(self) -> str:
        return "PARTIAL_FUNCTION_HAZARD"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        for file in model.files:
            for fn in file.functions:
                if fn.is_partial:
                    loc = SourceLocation(file_path=file.file_path, line_number=fn.line_number)
                    ev = EvidenceItem(
                        rule_name="HAZARD_PARTIAL_FUNCTION",
                        weight=0.92,
                        description=f"Function '{fn.name}' annotated '%partial', lacking termination or totality proof",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.PARTIAL_FUNCTION_HAZARD,
                            target_name=fn.name,
                            location=loc,
                            confidence=Confidence(0.92),
                            evidence=[ev],
                        )
                    )
        return detections


class UnsafePerformIoHazardRule(Rule):
    @property
    def name(self) -> str:
        return "UNSAFE_PERFORM_IO_HAZARD"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        unsafe_io_pattern = re.compile(r'\b(prim__unsafePerformIO|unsafePerformIO)\b')
        for file in model.files:
            for line_idx, line in enumerate(file.raw_content.splitlines(), start=1):
                if unsafe_io_pattern.search(line) and not line.strip().startswith("--"):
                    loc = SourceLocation(file_path=file.file_path, line_number=line_idx)
                    ev = EvidenceItem(
                        rule_name="HAZARD_UNSAFE_PERFORM_IO",
                        weight=0.95,
                        description=f"Direct unsafe IO bypass '{line.strip()}' compromises pure equational reasoning",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.UNSAFE_PERFORM_IO_HAZARD,
                            target_name="unsafePerformIO",
                            location=loc,
                            confidence=Confidence(0.95),
                            evidence=[ev],
                        )
                    )
        return detections


class IgnoredLinearResourceHazardRule(Rule):
    @property
    def name(self) -> str:
        return "IGNORED_LINEAR_RESOURCE_HAZARD"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        discard_pattern = re.compile(r'\(\s*1\s+_\s*:\s*[A-Z][a-zA-Z0-9_]*\s*\)')
        for file in model.files:
            for line_idx, line in enumerate(file.raw_content.splitlines(), start=1):
                if discard_pattern.search(line):
                    loc = SourceLocation(file_path=file.file_path, line_number=line_idx)
                    ev = EvidenceItem(
                        rule_name="HAZARD_DISCARDED_LINEAR_RESOURCE",
                        weight=0.95,
                        description=f"Linear resource discarded via wildcard pattern '(1 _ : ...)' in line: '{line.strip()}'",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.IGNORED_LINEAR_RESOURCE_HAZARD,
                            target_name="LinearResourceLeak",
                            location=loc,
                            confidence=Confidence(0.95),
                            evidence=[ev],
                        )
                    )
        return detections


class UnboundErasedRuntimeUseHazardRule(Rule):
    @property
    def name(self) -> str:
        return "UNBOUND_ERASED_RUNTIME_USE_HAZARD"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        erased_match_pattern = re.compile(r'case\s+\{0\s+[a-zA-Z0-9_]+\}\s+of')
        for file in model.files:
            for line_idx, line in enumerate(file.raw_content.splitlines(), start=1):
                if erased_match_pattern.search(line):
                    loc = SourceLocation(file_path=file.file_path, line_number=line_idx)
                    ev = EvidenceItem(
                        rule_name="HAZARD_ERASED_PROOF_RUNTIME_USE",
                        weight=0.90,
                        description=f"Attempted pattern match on erased proof variable at runtime: '{line.strip()}'",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.UNBOUND_ERASED_RUNTIME_USE_HAZARD,
                            target_name="ErasedMatch",
                            location=loc,
                            confidence=Confidence(0.90),
                            evidence=[ev],
                        )
                    )
        return detections


class NonExhaustivePatternHazardRule(Rule):
    @property
    def name(self) -> str:
        return "NON_EXHAUSTIVE_PATTERN_HAZARD"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        for file in model.files:
            for fn in file.functions:
                # Functions with no total assertion or with missing cases comment
                if not fn.is_total and "case" in fn.raw_body and "-- TODO: handle" in fn.raw_body:
                    loc = SourceLocation(file_path=file.file_path, line_number=fn.line_number)
                    ev = EvidenceItem(
                        rule_name="HAZARD_NON_EXHAUSTIVE_PATTERN",
                        weight=0.92,
                        description=f"Function '{fn.name}' has unhandled pattern cases failing exhaustiveness verification",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.NON_EXHAUSTIVE_PATTERN_HAZARD,
                            target_name=fn.name,
                            location=loc,
                            confidence=Confidence(0.92),
                            evidence=[ev],
                        )
                    )
        return detections
