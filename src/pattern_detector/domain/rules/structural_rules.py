import re
from typing import List
from .base import Rule
from ..code_model import CodeModel
from ..detection import Detection
from ..value_objects import PatternType, Confidence, SourceLocation, EvidenceItem


class InterfaceAdapterRule(Rule):
    @property
    def name(self) -> str:
        return "INTERFACE_ADAPTER"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        for file in model.files:
            for impl in file.implementations:
                loc = SourceLocation(file_path=file.file_path, line_number=impl.line_number)
                ev = EvidenceItem(
                    rule_name="STRUCTURAL_INTERFACE_ADAPTER",
                    weight=0.90,
                    description=f"Implementation adapts type '{impl.target_type}' to interface '{impl.interface_name}'",
                    location=loc,
                )
                detections.append(
                    Detection(
                        pattern_type=PatternType.INTERFACE_ADAPTER,
                        target_name=f"{impl.interface_name} {impl.target_type}",
                        location=loc,
                        confidence=Confidence(0.90),
                        evidence=[ev],
                    )
                )
        return detections


class TypeclassDecoratorRule(Rule):
    @property
    def name(self) -> str:
        return "TYPECLASS_DECORATOR"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        decorator_pattern = re.compile(r'\([A-Z][a-zA-Z0-9_]*\s+[a-z]\)\s*=>\s*[A-Z][a-zA-Z0-9_]*\s*\([A-Z][a-zA-Z0-9_]*\s+[a-z]\)')
        for file in model.files:
            for line_idx, line in enumerate(file.raw_content.splitlines(), start=1):
                if decorator_pattern.search(line):
                    loc = SourceLocation(file_path=file.file_path, line_number=line_idx)
                    ev = EvidenceItem(
                        rule_name="STRUCTURAL_TYPECLASS_DECORATOR",
                        weight=0.90,
                        description=f"Typeclass decorator augmenting interface constraints in line: '{line.strip()}'",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.TYPECLASS_DECORATOR,
                            target_name="InterfaceDecorator",
                            location=loc,
                            confidence=Confidence(0.90),
                            evidence=[ev],
                        )
                    )
        return detections


class DependentOpticsLensRule(Rule):
    @property
    def name(self) -> str:
        return "DEPENDENT_OPTICS_LENS"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        lens_pattern = re.compile(r'\bLens\b|\bPrism\b|\bIso\b|\bTraversal\b')
        for file in model.files:
            for fn in file.functions:
                if lens_pattern.search(fn.type_signature):
                    loc = SourceLocation(file_path=file.file_path, line_number=fn.line_number)
                    ev = EvidenceItem(
                        rule_name="STRUCTURAL_DEPENDENT_OPTICS",
                        weight=0.92,
                        description=f"Optics/Lens '{fn.name}' provides compositional traversal: {fn.type_signature}",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.DEPENDENT_OPTICS_LENS,
                            target_name=fn.name,
                            location=loc,
                            confidence=Confidence(0.92),
                            evidence=[ev],
                        )
                    )
        return detections


class DependentProxyWrapperRule(Rule):
    @property
    def name(self) -> str:
        return "DEPENDENT_PROXY_WRAPPER"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        for file in model.files:
            for d in file.data_types:
                if "Proxy" in d.name:
                    loc = SourceLocation(file_path=file.file_path, line_number=d.line_number)
                    ev = EvidenceItem(
                        rule_name="STRUCTURAL_PROXY_WRAPPER",
                        weight=0.90,
                        description=f"Proxy type '{d.name}' conveys type-level phantom tags without runtime overhead",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.DEPENDENT_PROXY_WRAPPER,
                            target_name=d.name,
                            location=loc,
                            confidence=Confidence(0.90),
                            evidence=[ev],
                        )
                    )
        return detections
