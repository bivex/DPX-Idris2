import re
from typing import List
from .base import Rule
from ..code_model import CodeModel
from ..detection import Detection
from ..value_objects import PatternType, Confidence, SourceLocation, EvidenceItem


class DependentTypeFactoryRule(Rule):
    @property
    def name(self) -> str:
        return "DEPENDENT_TYPE_FACTORY"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        for file in model.files:
            for fn in file.functions:
                # Functions taking term index (e.g. n : Nat) and producing indexed family (e.g. Vect n a)
                if re.search(r'\([a-zA-Z0-9_]+\s*:\s*Nat\)\s*->.*?->\s*[A-Z][a-zA-Z0-9_]*\s+[a-zA-Z0-9_]+', fn.type_signature):
                    loc = SourceLocation(file_path=file.file_path, line_number=fn.line_number)
                    ev = EvidenceItem(
                        rule_name="CREATIONAL_DEPENDENT_FACTORY",
                        weight=0.92,
                        description=f"Function '{fn.name}' acts as Factory constructing verified dependently indexed type: {fn.type_signature}",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.DEPENDENT_TYPE_FACTORY,
                            target_name=fn.name,
                            location=loc,
                            confidence=Confidence(0.92),
                            evidence=[ev],
                        )
                    )
        return detections


class SingletonProofWitnessRule(Rule):
    @property
    def name(self) -> str:
        return "SINGLETON_PROOF_WITNESS"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        for file in model.files:
            for line_idx, line in enumerate(file.raw_content.splitlines(), start=1):
                if "= Refl" in line or "= ()" in line:
                    loc = SourceLocation(file_path=file.file_path, line_number=line_idx)
                    ev = EvidenceItem(
                        rule_name="CREATIONAL_SINGLETON_WITNESS",
                        weight=0.92,
                        description=f"Singleton proof witness instantiated in line: '{line.strip()}'",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.SINGLETON_PROOF_WITNESS,
                            target_name="SingletonWitness",
                            location=loc,
                            confidence=Confidence(0.92),
                            evidence=[ev],
                        )
                    )
        return detections


class TypeLevelBuilderRule(Rule):
    @property
    def name(self) -> str:
        return "TYPE_LEVEL_BUILDER"

    def evaluate(self, model: CodeModel) -> List[Detection]:
        detections: List[Detection] = []
        for file in model.files:
            for d in file.data_types:
                if "Builder" in d.name and "->" in d.type_params:
                    loc = SourceLocation(file_path=file.file_path, line_number=d.line_number)
                    ev = EvidenceItem(
                        rule_name="CREATIONAL_TYPE_LEVEL_BUILDER",
                        weight=0.90,
                        description=f"Type-level builder '{d.name}' tracks construction phases via index parameters",
                        location=loc,
                    )
                    detections.append(
                        Detection(
                            pattern_type=PatternType.TYPE_LEVEL_BUILDER,
                            target_name=d.name,
                            location=loc,
                            confidence=Confidence(0.90),
                            evidence=[ev],
                        )
                    )
        return detections
