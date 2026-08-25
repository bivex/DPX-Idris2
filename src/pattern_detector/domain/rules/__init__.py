from typing import List
from .base import Rule
from .idiomatic_rules import (
    DependentTypeFamilyRule,
    QuantitativeTypeTheoryQttRule,
    TotalFunctionGuaranteeRule,
    DependentPairSigmaRule,
    ViewDependentPatternMatchingRule,
    DecidablePropertyProofRule,
    PropositionalEqualityProofRule,
    FirstClassTypeFunctionRule,
)
from .protocol_rules import (
    LinearStateMachineProtocolRule,
    LinearResourceCapabilityRule,
    NamedInterfaceImplementationRule,
    ElaborationScriptMacroRule,
)
from .creational_rules import (
    DependentTypeFactoryRule,
    SingletonProofWitnessRule,
    TypeLevelBuilderRule,
)
from .structural_rules import (
    InterfaceAdapterRule,
    TypeclassDecoratorRule,
    DependentOpticsLensRule,
    DependentProxyWrapperRule,
)
from .behavioral_rules import (
    ProofCarryingCommandRule,
    TypeDrivenStrategyRule,
    DependentObserverNotifierRule,
    TotalFiniteStateMachineRule,
    IteratorTraversablePipelineRule,
    MementoTypedSnapshotRule,
)
from .safety_rules import (
    UnsafeBelieveMeHazardRule,
    PartialFunctionHazardRule,
    UnsafePerformIoHazardRule,
    IgnoredLinearResourceHazardRule,
    UnboundErasedRuntimeUseHazardRule,
    NonExhaustivePatternHazardRule,
)
from .solid_principles_rules import (
    MonolithicModuleSrpRule,
    FatInterfaceIspRule,
    DependentSubtypingLspRule,
)


def get_default_rules() -> List[Rule]:
    return [
        # Idiomatic
        DependentTypeFamilyRule(),
        QuantitativeTypeTheoryQttRule(),
        TotalFunctionGuaranteeRule(),
        DependentPairSigmaRule(),
        ViewDependentPatternMatchingRule(),
        DecidablePropertyProofRule(),
        PropositionalEqualityProofRule(),
        FirstClassTypeFunctionRule(),
        # Protocols
        LinearStateMachineProtocolRule(),
        LinearResourceCapabilityRule(),
        NamedInterfaceImplementationRule(),
        ElaborationScriptMacroRule(),
        # Creational
        DependentTypeFactoryRule(),
        SingletonProofWitnessRule(),
        TypeLevelBuilderRule(),
        # Structural
        InterfaceAdapterRule(),
        TypeclassDecoratorRule(),
        DependentOpticsLensRule(),
        DependentProxyWrapperRule(),
        # Behavioral
        ProofCarryingCommandRule(),
        TypeDrivenStrategyRule(),
        DependentObserverNotifierRule(),
        TotalFiniteStateMachineRule(),
        IteratorTraversablePipelineRule(),
        MementoTypedSnapshotRule(),
        # Safety & Verification Hazards
        UnsafeBelieveMeHazardRule(),
        PartialFunctionHazardRule(),
        UnsafePerformIoHazardRule(),
        IgnoredLinearResourceHazardRule(),
        UnboundErasedRuntimeUseHazardRule(),
        NonExhaustivePatternHazardRule(),
        # SOLID Principles
        MonolithicModuleSrpRule(),
        FatInterfaceIspRule(),
        DependentSubtypingLspRule(),
    ]
