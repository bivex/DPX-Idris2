from enum import Enum
from dataclasses import dataclass
from typing import Optional


class PatternCategory(str, Enum):
    IDRIS2_IDIOMATIC = "idris2_idiomatic"
    LINEAR_PROTOCOLS = "linear_protocols"
    CREATIONAL = "creational"
    STRUCTURAL = "structural"
    BEHAVIORAL = "behavioral"
    SAFETY_HAZARDS = "safety_hazards"
    SOLID_PRINCIPLES = "solid_principles"


class PatternType(str, Enum):
    # Idris2 Idiomatic & Dependent Types
    DEPENDENT_TYPE_FAMILY = "dependent_type_family"
    QUANTITATIVE_TYPE_THEORY_QTT = "quantitative_type_theory_qtt"
    TOTAL_FUNCTION_GUARANTEE = "total_function_guarantee"
    DEPENDENT_PAIR_SIGMA = "dependent_pair_sigma"
    VIEW_DEPENDENT_PATTERN_MATCHING = "view_dependent_pattern_matching"
    DECIDABLE_PROPERTY_PROOF = "decidable_property_proof"
    PROPOSITIONAL_EQUALITY_PROOF = "propositional_equality_proof"
    FIRST_CLASS_TYPE_FUNCTION = "first_class_type_function"

    # Linear Protocols & Resources
    LINEAR_STATE_MACHINE_PROTOCOL = "linear_state_machine_protocol"
    LINEAR_RESOURCE_CAPABILITY = "linear_resource_capability"
    NAMED_INTERFACE_IMPLEMENTATION = "named_interface_implementation"
    ELABORATION_SCRIPT_MACRO = "elaboration_script_macro"

    # GoF Creational
    DEPENDENT_TYPE_FACTORY = "dependent_type_factory"
    SINGLETON_PROOF_WITNESS = "singleton_proof_witness"
    TYPE_LEVEL_BUILDER = "type_level_builder"

    # GoF Structural
    INTERFACE_ADAPTER = "interface_adapter"
    TYPECLASS_DECORATOR = "typeclass_decorator"
    DEPENDENT_OPTICS_LENS = "dependent_optics_lens"
    DEPENDENT_PROXY_WRAPPER = "dependent_proxy_wrapper"

    # GoF Behavioral
    PROOF_CARRYING_COMMAND = "proof_carrying_command"
    TYPE_DRIVEN_STRATEGY = "type_driven_strategy"
    DEPENDENT_OBSERVER_NOTIFIER = "dependent_observer_notifier"
    TOTAL_FINITE_STATE_MACHINE = "total_finite_state_machine"
    ITERATOR_TRAVERSABLE_PIPELINE = "iterator_traversable_pipeline"
    MEMENTO_TYPED_SNAPSHOT = "memento_typed_snapshot"

    # Safety & Verification Hazards
    UNSAFE_BELIEVE_ME_HAZARD = "unsafe_believe_me_hazard"
    PARTIAL_FUNCTION_HAZARD = "partial_function_hazard"
    UNSAFE_PERFORM_IO_HAZARD = "unsafe_perform_io_hazard"
    IGNORED_LINEAR_RESOURCE_HAZARD = "ignored_linear_resource_hazard"
    UNBOUND_ERASED_RUNTIME_USE_HAZARD = "unbound_erased_runtime_use_hazard"
    NON_EXHAUSTIVE_PATTERN_HAZARD = "non_exhaustive_pattern_hazard"

    # SOLID Principles
    MONOLITHIC_MODULE_SRP = "monolithic_module_srp"
    FAT_INTERFACE_ISP = "fat_interface_isp"
    DEPENDENT_SUBTYPING_LSP = "dependent_subtyping_lsp"


class ConfidenceLevel(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    VERY_HIGH = "VERY_HIGH"


@dataclass(frozen=True)
class SourceLocation:
    file_path: str
    line_number: int
    column_number: int = 1

    def __str__(self) -> str:
        return f"{self.file_path}:{self.line_number}:{self.column_number}"


@dataclass(frozen=True)
class EvidenceItem:
    rule_name: str
    weight: float
    description: str
    location: Optional[SourceLocation] = None


@dataclass
class Confidence:
    value: float  # 0.0 to 1.0

    @property
    def level(self) -> ConfidenceLevel:
        if self.value >= 0.85:
            return ConfidenceLevel.VERY_HIGH
        if self.value >= 0.70:
            return ConfidenceLevel.HIGH
        if self.value >= 0.50:
            return ConfidenceLevel.MEDIUM
        return ConfidenceLevel.LOW

    @property
    def percentage(self) -> int:
        return int(round(self.value * 100))
