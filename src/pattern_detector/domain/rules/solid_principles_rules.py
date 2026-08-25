from typing import List
from .base import Rule
from ..code_model import CodeModel
from ..detection import Detection
from ..value_objects import PatternType, Confidence, SourceLocation, EvidenceItem


class MonolithicModuleSrpRule(Rule):
    @property
    def name(self) -> str:
        return "MONOLITHIC_MODULE_SRP"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        for file in model.files:
            total_decls = len(file.data_types) + len(file.interfaces) + len(file.functions)
            if total_decls >= 15:
                loc = SourceLocation(file_path=file.file_path, line_number=1)
                ev = EvidenceItem(
                    rule_name="SOLID_SRP_MONOLITHIC_MODULE",
                    weight=0.85,
                    description=f"Module '{file.module_name or file.file_path}' defines {total_decls} declarations (>=15), violating SRP; decompose proofs and types into separate modules",
                    location=loc,
                )
                detections.append(
                    Detection(
                        pattern_type=PatternType.MONOLITHIC_MODULE_SRP,
                        target_name=file.module_name or file.file_path,
                        location=loc,
                        confidence=Confidence(0.85),
                        evidence=[ev],
                    )
                )
        return detections


class FatInterfaceIspRule(Rule):
    @property
    def name(self) -> str:
        return "FAT_INTERFACE_ISP"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        for file in model.files:
            for iface in file.interfaces:
                if iface.method_count >= 6:
                    loc = SourceLocation(file_path=file.file_path, line_number=iface.line_number)
                    ev = EvidenceItem(
                        rule_name="SOLID_ISP_FAT_INTERFACE",
                        weight=0.85,
                        description=f"Interface '{iface.name}' defines {iface.method_count} methods (>=6), violating Interface Segregation; decompose into composable sub-interfaces",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.FAT_INTERFACE_ISP,
                            target_name=iface.name,
                            location=loc,
                            confidence=Confidence(0.85),
                            evidence=[ev],
                        )
                    )
        return detections


class DependentSubtypingLspRule(Rule):
    @property
    def name(self) -> str:
        return "DEPENDENT_SUBTYPING_LSP"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        for file in model.files:
            for impl in file.implementations:
                # Checks if implementation uses believe_me in its body
                if any("believe_me" in m for m in impl.methods):
                    loc = SourceLocation(file_path=file.file_path, line_number=impl.line_number)
                    ev = EvidenceItem(
                        rule_name="SOLID_LSP_DEPENDENT_SUBTYPING",
                        weight=0.88,
                        description=f"Implementation for '{impl.interface_name}' violates Liskov Substitution Principle by forging proof laws with believe_me",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.DEPENDENT_SUBTYPING_LSP,
                            target_name=f"{impl.interface_name} {impl.target_type}",
                            location=loc,
                            confidence=Confidence(0.88),
                            evidence=[ev],
                        )
                    )
        return detections
