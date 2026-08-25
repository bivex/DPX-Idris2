import re
from typing import List
from .base import Rule
from ..code_model import CodeModel
from ..detection import Detection
from ..value_objects import PatternType, Confidence, SourceLocation, EvidenceItem


class DependentTypeFamilyRule(Rule):
    @property
    def name(self) -> str:
        return "DEPENDENT_TYPE_FAMILY"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        for file in model.files:
            for d in file.data_types:
                if d.is_dependent or ("->" in d.type_params and "Type" in d.type_params):
                    loc = SourceLocation(file_path=file.file_path, line_number=d.line_number)
                    ev = EvidenceItem(
                        rule_name="IDRIS2_DEPENDENT_TYPE_FAMILY",
                        weight=0.95,
                        description=f"Indexed dependent type family '{d.name}' encodes compile-time structural invariants: {d.type_params}",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.DEPENDENT_TYPE_FAMILY,
                            target_name=d.name,
                            location=loc,
                            confidence=Confidence(0.95),
                            evidence=[ev],
                        )
                    )
        return detections


class QuantitativeTypeTheoryQttRule(Rule):
    @property
    def name(self) -> str:
        return "QUANTITATIVE_TYPE_THEORY_QTT"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        qtt_pattern = re.compile(r'\(\s*(?:0|1)\s+[a-zA-Z0-9_]+\s*:\s*[^)]+\)')
        for file in model.files:
            for line_idx, line in enumerate(file.raw_content.splitlines(), start=1):
                if qtt_pattern.search(line):
                    loc = SourceLocation(file_path=file.file_path, line_number=line_idx)
                    ev = EvidenceItem(
                        rule_name="IDRIS2_QTT_MULTIPLICITY",
                        weight=0.95,
                        description=f"Quantitative Type Theory multiplicity annotation (0 erased / 1 linear): '{line.strip()}'",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.QUANTITATIVE_TYPE_THEORY_QTT,
                            target_name="QTTMultiplicity",
                            location=loc,
                            confidence=Confidence(0.95),
                            evidence=[ev],
                        )
                    )
        return detections


class TotalFunctionGuaranteeRule(Rule):
    @property
    def name(self) -> str:
        return "TOTAL_FUNCTION_GUARANTEE"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        for file in model.files:
            for fn in file.functions:
                if fn.is_total:
                    loc = SourceLocation(file_path=file.file_path, line_number=fn.line_number)
                    ev = EvidenceItem(
                        rule_name="IDRIS2_TOTAL_FUNCTION",
                        weight=0.95,
                        description=f"Function '{fn.name}' verified total (%total / %covering) guaranteeing termination",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.TOTAL_FUNCTION_GUARANTEE,
                            target_name=fn.name,
                            location=loc,
                            confidence=Confidence(0.95),
                            evidence=[ev],
                        )
                    )
        return detections


class DependentPairSigmaRule(Rule):
    @property
    def name(self) -> str:
        return "DEPENDENT_PAIR_SIGMA"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        sigma_pattern = re.compile(r'\(\s*[a-zA-Z0-9_]+\s*:\s*[^)]+\s*\*\*\s*[^)]+\)|\bDPair\b')
        for file in model.files:
            for line_idx, line in enumerate(file.raw_content.splitlines(), start=1):
                if sigma_pattern.search(line):
                    loc = SourceLocation(file_path=file.file_path, line_number=line_idx)
                    ev = EvidenceItem(
                        rule_name="IDRIS2_DEPENDENT_PAIR_SIGMA",
                        weight=0.92,
                        description=f"Dependent pair (Sigma / DPair) existential quantification: '{line.strip()}'",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.DEPENDENT_PAIR_SIGMA,
                            target_name="SigmaType",
                            location=loc,
                            confidence=Confidence(0.92),
                            evidence=[ev],
                        )
                    )
        return detections


class ViewDependentPatternMatchingRule(Rule):
    @property
    def name(self) -> str:
        return "VIEW_DEPENDENT_PATTERN_MATCHING"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        with_pattern = re.compile(r'\bwith\s*\([^\)]+\)|\bwith\s+[a-zA-Z0-9_]+')
        for file in model.files:
            for line_idx, line in enumerate(file.raw_content.splitlines(), start=1):
                if with_pattern.search(line) and not line.strip().startswith("--"):
                    loc = SourceLocation(file_path=file.file_path, line_number=line_idx)
                    ev = EvidenceItem(
                        rule_name="IDRIS2_VIEW_PATTERN_MATCHING",
                        weight=0.92,
                        description=f"Dependent view pattern matching with-clause in line: '{line.strip()}'",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.VIEW_DEPENDENT_PATTERN_MATCHING,
                            target_name="DependentView",
                            location=loc,
                            confidence=Confidence(0.92),
                            evidence=[ev],
                        )
                    )
        return detections


class DecidablePropertyProofRule(Rule):
    @property
    def name(self) -> str:
        return "DECIDABLE_PROPERTY_PROOF"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        dec_pattern = re.compile(r'\bDec\s*\([^\)]+\)|\bDecEq\b|\bYes\s+|\bNo\s+')
        for file in model.files:
            for line_idx, line in enumerate(file.raw_content.splitlines(), start=1):
                if dec_pattern.search(line):
                    loc = SourceLocation(file_path=file.file_path, line_number=line_idx)
                    ev = EvidenceItem(
                        rule_name="IDRIS2_DECIDABLE_PROPERTY",
                        weight=0.95,
                        description=f"Constructive decidability decision procedure in line: '{line.strip()}'",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.DECIDABLE_PROPERTY_PROOF,
                            target_name="DecidableProof",
                            location=loc,
                            confidence=Confidence(0.95),
                            evidence=[ev],
                        )
                    )
        return detections


class PropositionalEqualityProofRule(Rule):
    @property
    def name(self) -> str:
        return "PROPOSITIONAL_EQUALITY_PROOF"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        eq_pattern = re.compile(r'\bRefl\b|\bcong\b|\bsym\b|\btrans\b|\brewrite\s+')
        for file in model.files:
            for line_idx, line in enumerate(file.raw_content.splitlines(), start=1):
                if eq_pattern.search(line) and not line.strip().startswith("--"):
                    loc = SourceLocation(file_path=file.file_path, line_number=line_idx)
                    ev = EvidenceItem(
                        rule_name="IDRIS2_PROPOSITIONAL_EQUALITY",
                        weight=0.95,
                        description=f"Propositional equality witness or proof combinator in line: '{line.strip()}'",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.PROPOSITIONAL_EQUALITY_PROOF,
                            target_name="EqualityWitness",
                            location=loc,
                            confidence=Confidence(0.95),
                            evidence=[ev],
                        )
                    )
        return detections


class FirstClassTypeFunctionRule(Rule):
    @property
    def name(self) -> str:
        return "FIRST_CLASS_TYPE_FUNCTION"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        for file in model.files:
            for fn in file.functions:
                if fn.type_signature.endswith("-> Type") or fn.type_signature.strip() == "Type":
                    loc = SourceLocation(file_path=file.file_path, line_number=fn.line_number)
                    ev = EvidenceItem(
                        rule_name="IDRIS2_FIRST_CLASS_TYPE_FUNCTION",
                        weight=0.92,
                        description=f"Function '{fn.name}' computes first-class types: {fn.type_signature}",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.FIRST_CLASS_TYPE_FUNCTION,
                            target_name=fn.name,
                            location=loc,
                            confidence=Confidence(0.92),
                            evidence=[ev],
                        )
                    )
        return detections
