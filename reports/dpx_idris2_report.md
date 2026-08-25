# 📐 DPX-Idris2 Analysis Report

- **Target Path**: `benchmarks/verified_financial_state_machine.idr`
- **Scanned Files**: `1`
- **Execution Time**: `0.0009s`
- **Total Detections**: `25`

## 📊 Category Breakdown

| Category | Detections |
|---|:---:|
| `idris2_idiomatic` | 18 |
| `safety_hazards` | 3 |
| `linear_protocols` | 2 |
| `creational` | 1 |
| `behavioral` | 1 |

## 🔍 Findings & Detections

| # | Category | Pattern Type | Target | Confidence | Location | Summary |
|---|---|---|---|:---:|---|---|
| 1 | `idris2_idiomatic` | `dependent_type_family` | `Vect` | **95%** [VERY_HIGH] | `verified_financial_state_machine.idr:6` | Indexed dependent type family (e.g. Vect n a, Fin n) enforcing compile-time data structural invariants. |
| 2 | `idris2_idiomatic` | `dependent_type_family` | `Session` | **95%** [VERY_HIGH] | `verified_financial_state_machine.idr:21` | Indexed dependent type family (e.g. Vect n a, Fin n) enforcing compile-time data structural invariants. |
| 3 | `idris2_idiomatic` | `quantitative_type_theory_qtt` | `QTTMultiplicity` | **95%** [VERY_HIGH] | `verified_financial_state_machine.idr:24` | Idris 2 QTT multiplicities (0 erased proofs, 1 linear resource tracking, omega unrestricted). |
| 4 | `idris2_idiomatic` | `quantitative_type_theory_qtt` | `QTTMultiplicity` | **95%** [VERY_HIGH] | `verified_financial_state_machine.idr:31` | Idris 2 QTT multiplicities (0 erased proofs, 1 linear resource tracking, omega unrestricted). |
| 5 | `idris2_idiomatic` | `quantitative_type_theory_qtt` | `QTTMultiplicity` | **95%** [VERY_HIGH] | `verified_financial_state_machine.idr:66` | Idris 2 QTT multiplicities (0 erased proofs, 1 linear resource tracking, omega unrestricted). |
| 6 | `idris2_idiomatic` | `total_function_guarantee` | `checkSettlePermitted` | **95%** [VERY_HIGH] | `verified_financial_state_machine.idr:48` | Totality assertion (%total / %covering) guaranteeing function termination and complete pattern coverage. |
| 7 | `idris2_idiomatic` | `total_function_guarantee` | `inspectBalanceVector` | **95%** [VERY_HIGH] | `verified_financial_state_machine.idr:56` | Totality assertion (%total / %covering) guaranteeing function termination and complete pattern coverage. |
| 8 | `idris2_idiomatic` | `total_function_guarantee` | `stepTransition` | **95%** [VERY_HIGH] | `verified_financial_state_machine.idr:64` | Totality assertion (%total / %covering) guaranteeing function termination and complete pattern coverage. |
| 9 | `idris2_idiomatic` | `total_function_guarantee` | `generateBalances` | **95%** [VERY_HIGH] | `verified_financial_state_machine.idr:70` | Totality assertion (%total / %covering) guaranteeing function termination and complete pattern coverage. |
| 10 | `idris2_idiomatic` | `total_function_guarantee` | `unsafeTransactionBypass` | **95%** [VERY_HIGH] | `verified_financial_state_machine.idr:77` | Totality assertion (%total / %covering) guaranteeing function termination and complete pattern coverage. |
| 11 | `idris2_idiomatic` | `total_function_guarantee` | `unsafePurityBreach` | **95%** [VERY_HIGH] | `verified_financial_state_machine.idr:81` | Totality assertion (%total / %covering) guaranteeing function termination and complete pattern coverage. |
| 12 | `idris2_idiomatic` | `dependent_pair_sigma` | `SigmaType` | **92%** [VERY_HIGH] | `verified_financial_state_machine.idr:43` | Dependent pair (x : A ** P x) packing existential witness and dependent invariant proof. |
| 13 | `idris2_idiomatic` | `view_dependent_pattern_matching` | `DependentView` | **92%** [VERY_HIGH] | `verified_financial_state_machine.idr:59` | Dependent view pattern matching (with (...) syntax) decomposing data into specialized forms. |
| 14 | `idris2_idiomatic` | `decidable_property_proof` | `DecidableProof` | **95%** [VERY_HIGH] | `verified_financial_state_machine.idr:50` | Constructive decidability proof (Dec (x = y) / DecEq) providing computational decision procedure. |
| 15 | `idris2_idiomatic` | `decidable_property_proof` | `DecidableProof` | **95%** [VERY_HIGH] | `verified_financial_state_machine.idr:52` | Constructive decidability proof (Dec (x = y) / DecEq) providing computational decision procedure. |
| 16 | `idris2_idiomatic` | `decidable_property_proof` | `DecidableProof` | **95%** [VERY_HIGH] | `verified_financial_state_machine.idr:53` | Constructive decidability proof (Dec (x = y) / DecEq) providing computational decision procedure. |
| 17 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `verified_financial_state_machine.idr:52` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 18 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `verified_financial_state_machine.idr:53` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 19 | `linear_protocols` | `linear_resource_capability` | `Int` | **95%** [VERY_HIGH] | `verified_financial_state_machine.idr:31` | 1-multiplicity capability token (1 cap : Capability) preventing double-free, use-after-free, or leaks. |
| 20 | `linear_protocols` | `linear_resource_capability` | `Capability` | **95%** [VERY_HIGH] | `verified_financial_state_machine.idr:66` | 1-multiplicity capability token (1 cap : Capability) preventing double-free, use-after-free, or leaks. |
| 21 | `creational` | `dependent_type_factory` | `generateBalances` | **92%** [VERY_HIGH] | `verified_financial_state_machine.idr:70` | Factory pattern constructing verified dependently indexed data structures (e.g. replicate, generate). |
| 22 | `behavioral` | `total_finite_state_machine` | `stepTransition` | **95%** [VERY_HIGH] | `verified_financial_state_machine.idr:64` | Total verified state machine guaranteeing exhaustive event handling across all valid states. |
| 23 | `safety_hazards` | `unsafe_believe_me_hazard` | `believe_me` | **95%** [VERY_HIGH] | `verified_financial_state_machine.idr:80` | Use of believe_me / idris_crash forging proof invariants without verification, risking segfaults. |
| 24 | `safety_hazards` | `partial_function_hazard` | `unsafeTransactionBypass` | **92%** [VERY_HIGH] | `verified_financial_state_machine.idr:77` | Explicit %partial annotation or unproven partiality risking non-termination and runtime crashes. |
| 25 | `safety_hazards` | `unsafe_perform_io_hazard` | `unsafePerformIO` | **95%** [VERY_HIGH] | `verified_financial_state_machine.idr:85` | Unsafe IO execution via prim__unsafePerformIO breaking pure equational reasoning. |
