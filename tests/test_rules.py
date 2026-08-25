import pytest
from pattern_detector.domain.value_objects import PatternType
from pattern_detector.domain.code_model import CodeModel
from pattern_detector.adapters.inbound.parsers.idris2_parser import RegexIdris2Parser
from pattern_detector.adapters.inbound.detectors.idris2_detector import Idris2PatternDetector


COMPREHENSIVE_IDRIS2_CODE = """
module System.Verified.Security

import Data.Vect

export
data Vect : Nat -> Type -> Type where
  Nil  : Vect Z a
  (::) : a -> Vect n a -> Vect (S n) a

export
data State : Step -> Type where
  Open : State Ready

export
data Command : State -> State -> Type where
  Execute : Command Ready Finished

[CustomOrd] Ord User where
  compare x y = EQ

%total
lookupDec : (x : Nat) -> (y : Nat) -> Dec (x = y)
lookupDec x y = case decEq x y of
  Yes prf => Yes prf
  No contra => No contra

%total
createVect : (n : Nat) -> a -> Vect n a
createVect Z x = Nil
createVect (S k) x = x :: createVect k x

%total
stepTransition : (s : State) -> (1 cap : Capability) -> State
stepTransition s cap = s

%total
withView : Vect n a -> String
withView xs with (xs)
  withView xs | [] = "empty"
  withView xs | (x :: ys) = "cons"

%total
proofEqual : (n : Nat) -> n = n
proofEqual n = Refl

%partial
unsafeBypass : Nat -> Nat
unsafeBypass n = believe_me n
"""


def test_rule_evaluations():
    parser = RegexIdris2Parser()
    file_ast = parser.parse_file("System/Verified/Security.idr", COMPREHENSIVE_IDRIS2_CODE)

    model = CodeModel()
    model.add_file(file_ast)

    detector = Idris2PatternDetector()
    report = detector.detect(model)

    detected_types = {d.pattern_type for d in report.detections}

    # Idiomatic & Dependent Types
    assert PatternType.DEPENDENT_TYPE_FAMILY in detected_types
    assert PatternType.TOTAL_FUNCTION_GUARANTEE in detected_types
    assert PatternType.DECIDABLE_PROPERTY_PROOF in detected_types
    assert PatternType.PROPOSITIONAL_EQUALITY_PROOF in detected_types
    assert PatternType.VIEW_DEPENDENT_PATTERN_MATCHING in detected_types

    # Protocols & Creational & Behavioral
    assert PatternType.LINEAR_STATE_MACHINE_PROTOCOL in detected_types
    assert PatternType.LINEAR_RESOURCE_CAPABILITY in detected_types
    assert PatternType.NAMED_INTERFACE_IMPLEMENTATION in detected_types
    assert PatternType.DEPENDENT_TYPE_FACTORY in detected_types
    assert PatternType.SINGLETON_PROOF_WITNESS in detected_types
    assert PatternType.PROOF_CARRYING_COMMAND in detected_types
    assert PatternType.TOTAL_FINITE_STATE_MACHINE in detected_types

    # Safety Hazards
    assert PatternType.UNSAFE_BELIEVE_ME_HAZARD in detected_types
    assert PatternType.PARTIAL_FUNCTION_HAZARD in detected_types
