import re
from typing import List
from .base import Rule
from ..code_model import CodeModel
from ..detection import Detection
from ..value_objects import PatternType, Confidence, SourceLocation, EvidenceItem


class LinearStateMachineProtocolRule(Rule):
    @property
    def name(self) -> str:
        return "LINEAR_STATE_MACHINE_PROTOCOL"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        protocol_pattern = re.compile(r'\bdata\s+([A-Z][a-zA-Z0-9_]*)\s*:\s*[A-Z][a-zA-Z0-9_]*\s*->\s*Type\b')
        for file in model.files:
            for d in file.data_types:
                if protocol_pattern.search(d.type_params) or ("State" in d.name and "->" in d.type_params):
                    loc = SourceLocation(file_path=file.file_path, line_number=d.line_number)
                    ev = EvidenceItem(
                        rule_name="PROTOCOL_LINEAR_STATE_MACHINE",
                        weight=0.95,
                        description=f"Linear protocol type '{d.name}' indexes valid protocol states: {d.type_params}",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.LINEAR_STATE_MACHINE_PROTOCOL,
                            target_name=d.name,
                            location=loc,
                            confidence=Confidence(0.95),
                            evidence=[ev],
                        )
                    )
        return detections


class LinearResourceCapabilityRule(Rule):
    @property
    def name(self) -> str:
        return "LINEAR_RESOURCE_CAPABILITY"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        linear_cap_pattern = re.compile(r'\(\s*1\s+[a-zA-Z0-9_]+\s*:\s*([A-Z][a-zA-Z0-9_]*)\s*\)')
        for file in model.files:
            for line_idx, line in enumerate(file.raw_content.splitlines(), start=1):
                m = linear_cap_pattern.search(line)
                if m:
                    cap_type = m.group(1)
                    loc = SourceLocation(file_path=file.file_path, line_number=line_idx)
                    ev = EvidenceItem(
                        rule_name="PROTOCOL_LINEAR_CAPABILITY",
                        weight=0.95,
                        description=f"1-multiplicity linear capability token '{cap_type}' enforces linear lifecycle safety",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.LINEAR_RESOURCE_CAPABILITY,
                            target_name=cap_type,
                            location=loc,
                            confidence=Confidence(0.95),
                            evidence=[ev],
                        )
                    )
        return detections


class NamedInterfaceImplementationRule(Rule):
    @property
    def name(self) -> str:
        return "NAMED_INTERFACE_IMPLEMENTATION"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        for file in model.files:
            for impl in file.implementations:
                if impl.named_impl:
                    loc = SourceLocation(file_path=file.file_path, line_number=impl.line_number)
                    ev = EvidenceItem(
                        rule_name="PROTOCOL_NAMED_IMPLEMENTATION",
                        weight=0.92,
                        description=f"Named implementation '[{impl.named_impl}]' provides disambiguated instance for '{impl.interface_name}'",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.NAMED_INTERFACE_IMPLEMENTATION,
                            target_name=f"[{impl.named_impl}] {impl.interface_name}",
                            location=loc,
                            confidence=Confidence(0.92),
                            evidence=[ev],
                        )
                    )
        return detections


class ElaborationScriptMacroRule(Rule):
    @property
    def name(self) -> str:
        return "ELABORATION_SCRIPT_MACRO"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        macro_pattern = re.compile(r'%macro\b|\bElab\s+[a-zA-Z0-9_]+|\bderive\b')
        for file in model.files:
            for line_idx, line in enumerate(file.raw_content.splitlines(), start=1):
                if macro_pattern.search(line):
                    loc = SourceLocation(file_path=file.file_path, line_number=line_idx)
                    ev = EvidenceItem(
                        rule_name="PROTOCOL_ELABORATION_MACRO",
                        weight=0.90,
                        description=f"Elaboration script / metaprogramming macro in line: '{line.strip()}'",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.ELABORATION_SCRIPT_MACRO,
                            target_name="ElabMacro",
                            location=loc,
                            confidence=Confidence(0.90),
                            evidence=[ev],
                        )
                    )
        return detections
