from dataclasses import dataclass
from typing import Dict
from .value_objects import PatternCategory, PatternType


@dataclass(frozen=True)
class PatternMetadata:
    pattern_type: PatternType
    name: str
    category: PatternCategory
    description: str
    default_weight: float


PATTERN_CATALOG: Dict[PatternType, PatternMetadata] = {
    # Idris2 Idiomatic & Dependent Types
    PatternType.DEPENDENT_TYPE_FAMILY: PatternMetadata(
        pattern_type=PatternType.DEPENDENT_TYPE_FAMILY,
        name="Dependent Type Family",
        category=PatternCategory.IDRIS2_IDIOMATIC,
        description="Indexed dependent type family (e.g. Vect n a, Fin n) enforcing compile-time data structural invariants.",
        default_weight=0.95,
    ),
    PatternType.QUANTITATIVE_TYPE_THEORY_QTT: PatternMetadata(
        pattern_type=PatternType.QUANTITATIVE_TYPE_THEORY_QTT,
        name="Quantitative Type Theory (QTT)",
        category=PatternCategory.IDRIS2_IDIOMATIC,
        description="Idris 2 QTT multiplicities (0 erased proofs, 1 linear resource tracking, omega unrestricted).",
        default_weight=0.95,
    ),
    PatternType.TOTAL_FUNCTION_GUARANTEE: PatternMetadata(
        pattern_type=PatternType.TOTAL_FUNCTION_GUARANTEE,
        name="Total Function Guarantee",
        category=PatternCategory.IDRIS2_IDIOMATIC,
        description="Totality assertion (%total / %covering) guaranteeing function termination and complete pattern coverage.",
        default_weight=0.95,
    ),
    PatternType.DEPENDENT_PAIR_SIGMA: PatternMetadata(
        pattern_type=PatternType.DEPENDENT_PAIR_SIGMA,
        name="Dependent Pair (Sigma / DPair)",
        category=PatternCategory.IDRIS2_IDIOMATIC,
        description="Dependent pair (x : A ** P x) packing existential witness and dependent invariant proof.",
        default_weight=0.92,
    ),
    PatternType.VIEW_DEPENDENT_PATTERN_MATCHING: PatternMetadata(
        pattern_type=PatternType.VIEW_DEPENDENT_PATTERN_MATCHING,
        name="View Dependent Pattern Matching",
        category=PatternCategory.IDRIS2_IDIOMATIC,
        description="Dependent view pattern matching (with (...) syntax) decomposing data into specialized forms.",
        default_weight=0.92,
    ),
    PatternType.DECIDABLE_PROPERTY_PROOF: PatternMetadata(
        pattern_type=PatternType.DECIDABLE_PROPERTY_PROOF,
        name="Decidable Property Proof",
        category=PatternCategory.IDRIS2_IDIOMATIC,
        description="Constructive decidability proof (Dec (x = y) / DecEq) providing computational decision procedure.",
        default_weight=0.95,
    ),
    PatternType.PROPOSITIONAL_EQUALITY_PROOF: PatternMetadata(
        pattern_type=PatternType.PROPOSITIONAL_EQUALITY_PROOF,
        name="Propositional Equality Proof",
        category=PatternCategory.IDRIS2_IDIOMATIC,
        description="Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence.",
        default_weight=0.95,
    ),
    PatternType.FIRST_CLASS_TYPE_FUNCTION: PatternMetadata(
        pattern_type=PatternType.FIRST_CLASS_TYPE_FUNCTION,
        name="First-Class Type Function",
        category=PatternCategory.IDRIS2_IDIOMATIC,
        description="Functions computing types as first-class values at compile time based on term arguments.",
        default_weight=0.92,
    ),

    # Linear Protocols & Resources
    PatternType.LINEAR_STATE_MACHINE_PROTOCOL: PatternMetadata(
        pattern_type=PatternType.LINEAR_STATE_MACHINE_PROTOCOL,
        name="Linear State Machine Protocol",
        category=PatternCategory.LINEAR_PROTOCOLS,
        description="Linear type-level protocol encoding valid state transitions (e.g. State : Step -> Type).",
        default_weight=0.95,
    ),
    PatternType.LINEAR_RESOURCE_CAPABILITY: PatternMetadata(
        pattern_type=PatternType.LINEAR_RESOURCE_CAPABILITY,
        name="Linear Resource Capability",
        category=PatternCategory.LINEAR_PROTOCOLS,
        description="1-multiplicity capability token (1 cap : Capability) preventing double-free, use-after-free, or leaks.",
        default_weight=0.95,
    ),
    PatternType.NAMED_INTERFACE_IMPLEMENTATION: PatternMetadata(
        pattern_type=PatternType.NAMED_INTERFACE_IMPLEMENTATION,
        name="Named Interface Implementation",
        category=PatternCategory.LINEAR_PROTOCOLS,
        description="Explicit named interface implementation ([NamedImpl] Interface T) resolving instance ambiguity.",
        default_weight=0.92,
    ),
    PatternType.ELABORATION_SCRIPT_MACRO: PatternMetadata(
        pattern_type=PatternType.ELABORATION_SCRIPT_MACRO,
        name="Elaboration Script Macro",
        category=PatternCategory.LINEAR_PROTOCOLS,
        description="Metaprogramming elaboration macro (%macro / Elab) synthesizing AST nodes during elaboration.",
        default_weight=0.90,
    ),

    # GoF Creational
    PatternType.DEPENDENT_TYPE_FACTORY: PatternMetadata(
        pattern_type=PatternType.DEPENDENT_TYPE_FACTORY,
        name="Dependent Type Factory",
        category=PatternCategory.CREATIONAL,
        description="Factory pattern constructing verified dependently indexed data structures (e.g. replicate, generate).",
        default_weight=0.92,
    ),
    PatternType.SINGLETON_PROOF_WITNESS: PatternMetadata(
        pattern_type=PatternType.SINGLETON_PROOF_WITNESS,
        name="Singleton Proof Witness",
        category=PatternCategory.CREATIONAL,
        description="Singleton value serving as canonical type-level proof witness (Refl, (), Unit).",
        default_weight=0.92,
    ),
    PatternType.TYPE_LEVEL_BUILDER: PatternMetadata(
        pattern_type=PatternType.TYPE_LEVEL_BUILDER,
        name="Type-Level Builder",
        category=PatternCategory.CREATIONAL,
        description="Type-level builder pattern tracking mandatory initialized fields in type index before instantiation.",
        default_weight=0.90,
    ),

    # GoF Structural
    PatternType.INTERFACE_ADAPTER: PatternMetadata(
        pattern_type=PatternType.INTERFACE_ADAPTER,
        name="Interface Adapter",
        category=PatternCategory.STRUCTURAL,
        description="Adapter pattern adapting foreign types to interfaces via implementation declarations.",
        default_weight=0.90,
    ),
    PatternType.TYPECLASS_DECORATOR: PatternMetadata(
        pattern_type=PatternType.TYPECLASS_DECORATOR,
        name="Typeclass Decorator",
        category=PatternCategory.STRUCTURAL,
        description="Decorator pattern augmenting interface constraints with additional derived capabilities.",
        default_weight=0.90,
    ),
    PatternType.DEPENDENT_OPTICS_LENS: PatternMetadata(
        pattern_type=PatternType.DEPENDENT_OPTICS_LENS,
        name="Dependent Optics & Lens",
        category=PatternCategory.STRUCTURAL,
        description="Dependent optics and lenses providing compositional record and container traversal.",
        default_weight=0.92,
    ),
    PatternType.DEPENDENT_PROXY_WRAPPER: PatternMetadata(
        pattern_type=PatternType.DEPENDENT_PROXY_WRAPPER,
        name="Dependent Proxy Wrapper",
        category=PatternCategory.STRUCTURAL,
        description="Proxy type conveying type-level tags and phantom parameters without runtime memory overhead.",
        default_weight=0.90,
    ),

    # GoF Behavioral
    PatternType.PROOF_CARRYING_COMMAND: PatternMetadata(
        pattern_type=PatternType.PROOF_CARRYING_COMMAND,
        name="Proof-Carrying Command",
        category=PatternCategory.BEHAVIORAL,
        description="Command pattern carrying proofs of preconditions and valid state transitions.",
        default_weight=0.95,
    ),
    PatternType.TYPE_DRIVEN_STRATEGY: PatternMetadata(
        pattern_type=PatternType.TYPE_DRIVEN_STRATEGY,
        name="Type-Driven Strategy",
        category=PatternCategory.BEHAVIORAL,
        description="Strategy pattern selecting algorithmic implementations driven by compile-time type flags.",
        default_weight=0.92,
    ),
    PatternType.DEPENDENT_OBSERVER_NOTIFIER: PatternMetadata(
        pattern_type=PatternType.DEPENDENT_OBSERVER_NOTIFIER,
        name="Dependent Observer Notifier",
        category=PatternCategory.BEHAVIORAL,
        description="Observer pattern with typed event listener registrations and typed signal dispatch.",
        default_weight=0.90,
    ),
    PatternType.TOTAL_FINITE_STATE_MACHINE: PatternMetadata(
        pattern_type=PatternType.TOTAL_FINITE_STATE_MACHINE,
        name="Total Finite State Machine",
        category=PatternCategory.BEHAVIORAL,
        description="Total verified state machine guaranteeing exhaustive event handling across all valid states.",
        default_weight=0.95,
    ),
    PatternType.ITERATOR_TRAVERSABLE_PIPELINE: PatternMetadata(
        pattern_type=PatternType.ITERATOR_TRAVERSABLE_PIPELINE,
        name="Iterator Traversable Pipeline",
        category=PatternCategory.BEHAVIORAL,
        description="Higher-order iterator pipeline traversing dependent containers (traverse, for_, foldl).",
        default_weight=0.90,
    ),
    PatternType.MEMENTO_TYPED_SNAPSHOT: PatternMetadata(
        pattern_type=PatternType.MEMENTO_TYPED_SNAPSHOT,
        name="Memento Typed Snapshot",
        category=PatternCategory.BEHAVIORAL,
        description="Memento pattern capturing and restoring verified snapshots of protocol states.",
        default_weight=0.90,
    ),

    # Safety & Verification Hazards
    PatternType.UNSAFE_BELIEVE_ME_HAZARD: PatternMetadata(
        pattern_type=PatternType.UNSAFE_BELIEVE_ME_HAZARD,
        name="Unsafe believe_me Proof Hazard",
        category=PatternCategory.SAFETY_HAZARDS,
        description="Use of believe_me / idris_crash forging proof invariants without verification, risking segfaults.",
        default_weight=0.95,
    ),
    PatternType.PARTIAL_FUNCTION_HAZARD: PatternMetadata(
        pattern_type=PatternType.PARTIAL_FUNCTION_HAZARD,
        name="Partial Function Hazard",
        category=PatternCategory.SAFETY_HAZARDS,
        description="Explicit %partial annotation or unproven partiality risking non-termination and runtime crashes.",
        default_weight=0.92,
    ),
    PatternType.UNSAFE_PERFORM_IO_HAZARD: PatternMetadata(
        pattern_type=PatternType.UNSAFE_PERFORM_IO_HAZARD,
        name="unsafePerformIO Purity Bypass Hazard",
        category=PatternCategory.SAFETY_HAZARDS,
        description="Unsafe IO execution via prim__unsafePerformIO breaking pure equational reasoning.",
        default_weight=0.95,
    ),
    PatternType.IGNORED_LINEAR_RESOURCE_HAZARD: PatternMetadata(
        pattern_type=PatternType.IGNORED_LINEAR_RESOURCE_HAZARD,
        name="Ignored Linear Resource Hazard",
        category=PatternCategory.SAFETY_HAZARDS,
        description="Dropping or discarding linear resource without proper consumption, causing resource leaks.",
        default_weight=0.95,
    ),
    PatternType.UNBOUND_ERASED_RUNTIME_USE_HAZARD: PatternMetadata(
        pattern_type=PatternType.UNBOUND_ERASED_RUNTIME_USE_HAZARD,
        name="Unbound Erased Proof Runtime Hazard",
        category=PatternCategory.SAFETY_HAZARDS,
        description="Attempting to pattern match on an erased proof variable (0 multiplicity) in runtime context.",
        default_weight=0.90,
    ),
    PatternType.NON_EXHAUSTIVE_PATTERN_HAZARD: PatternMetadata(
        pattern_type=PatternType.NON_EXHAUSTIVE_PATTERN_HAZARD,
        name="Non-Exhaustive Pattern Match Hazard",
        category=PatternCategory.SAFETY_HAZARDS,
        description="Incomplete pattern match failing totality verification on dependent cases.",
        default_weight=0.92,
    ),

    # SOLID Principles in Dependent Types
    PatternType.MONOLITHIC_MODULE_SRP: PatternMetadata(
        pattern_type=PatternType.MONOLITHIC_MODULE_SRP,
        name="Monolithic Module (SRP Violation)",
        category=PatternCategory.SOLID_PRINCIPLES,
        description="Module declaring excessive types, proofs, and functions (>20), violating Single Responsibility.",
        default_weight=0.85,
    ),
    PatternType.FAT_INTERFACE_ISP: PatternMetadata(
        pattern_type=PatternType.FAT_INTERFACE_ISP,
        name="Fat Interface (ISP Violation)",
        category=PatternCategory.SOLID_PRINCIPLES,
        description="Interface declaring excessive methods (>6), violating Interface Segregation Principle.",
        default_weight=0.85,
    ),
    PatternType.DEPENDENT_SUBTYPING_LSP: PatternMetadata(
        pattern_type=PatternType.DEPENDENT_SUBTYPING_LSP,
        name="Dependent Subtyping (LSP Violation)",
        category=PatternCategory.SOLID_PRINCIPLES,
        description="Implementation violating algebraic interface laws or narrowing dependent postconditions.",
        default_weight=0.88,
    ),
}
