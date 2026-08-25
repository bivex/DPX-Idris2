# 📐 DPX-Idris2 Analysis Report

- **Target Path**: `benchmarks/real_world/Fin.idr`
- **Scanned Files**: `4`
- **Execution Time**: `0.0071s`
- **Total Detections**: `126`

## 📊 Category Breakdown

| Category | Detections |
|---|:---:|
| `idris2_idiomatic` | 89 |
| `creational` | 18 |
| `behavioral` | 12 |
| `safety_hazards` | 3 |
| `solid_principles` | 3 |
| `structural` | 1 |

## 🔍 Findings & Detections

| # | Category | Pattern Type | Target | Confidence | Location | Summary |
|---|---|---|---|:---:|---|---|
| 1 | `idris2_idiomatic` | `dependent_type_family` | `Fin` | **95%** [VERY_HIGH] | `Fin.idr:18` | Indexed dependent type family (e.g. Vect n a, Fin n) enforcing compile-time data structural invariants. |
| 2 | `idris2_idiomatic` | `dependent_type_family` | `Pointwise` | **95%** [VERY_HIGH] | `Fin.idr:303` | Indexed dependent type family (e.g. Vect n a, Fin n) enforcing compile-time data structural invariants. |
| 3 | `idris2_idiomatic` | `dependent_type_family` | `Vect` | **95%** [VERY_HIGH] | `Vect.idr:14` | Indexed dependent type family (e.g. Vect n a, Fin n) enforcing compile-time data structural invariants. |
| 4 | `idris2_idiomatic` | `quantitative_type_theory_qtt` | `QTTMultiplicity` | **95%** [VERY_HIGH] | `Fin.idr:25` | Idris 2 QTT multiplicities (0 erased proofs, 1 linear resource tracking, omega unrestricted). |
| 5 | `idris2_idiomatic` | `quantitative_type_theory_qtt` | `QTTMultiplicity` | **95%** [VERY_HIGH] | `Fin.idr:104` | Idris 2 QTT multiplicities (0 erased proofs, 1 linear resource tracking, omega unrestricted). |
| 6 | `idris2_idiomatic` | `quantitative_type_theory_qtt` | `QTTMultiplicity` | **95%** [VERY_HIGH] | `Fin.idr:344` | Idris 2 QTT multiplicities (0 erased proofs, 1 linear resource tracking, omega unrestricted). |
| 7 | `idris2_idiomatic` | `quantitative_type_theory_qtt` | `QTTMultiplicity` | **95%** [VERY_HIGH] | `Fin.idr:360` | Idris 2 QTT multiplicities (0 erased proofs, 1 linear resource tracking, omega unrestricted). |
| 8 | `idris2_idiomatic` | `quantitative_type_theory_qtt` | `QTTMultiplicity` | **95%** [VERY_HIGH] | `Fin.idr:385` | Idris 2 QTT multiplicities (0 erased proofs, 1 linear resource tracking, omega unrestricted). |
| 9 | `idris2_idiomatic` | `quantitative_type_theory_qtt` | `QTTMultiplicity` | **95%** [VERY_HIGH] | `Fin.idr:410` | Idris 2 QTT multiplicities (0 erased proofs, 1 linear resource tracking, omega unrestricted). |
| 10 | `idris2_idiomatic` | `quantitative_type_theory_qtt` | `QTTMultiplicity` | **95%** [VERY_HIGH] | `Vect.idr:263` | Idris 2 QTT multiplicities (0 erased proofs, 1 linear resource tracking, omega unrestricted). |
| 11 | `idris2_idiomatic` | `quantitative_type_theory_qtt` | `QTTMultiplicity` | **95%** [VERY_HIGH] | `Vect.idr:268` | Idris 2 QTT multiplicities (0 erased proofs, 1 linear resource tracking, omega unrestricted). |
| 12 | `idris2_idiomatic` | `quantitative_type_theory_qtt` | `QTTMultiplicity` | **95%** [VERY_HIGH] | `Vect.idr:915` | Idris 2 QTT multiplicities (0 erased proofs, 1 linear resource tracking, omega unrestricted). |
| 13 | `idris2_idiomatic` | `quantitative_type_theory_qtt` | `QTTMultiplicity` | **95%** [VERY_HIGH] | `Vect.idr:920` | Idris 2 QTT multiplicities (0 erased proofs, 1 linear resource tracking, omega unrestricted). |
| 14 | `idris2_idiomatic` | `dependent_pair_sigma` | `SigmaType` | **92%** [VERY_HIGH] | `Vect.idr:3` | Dependent pair (x : A ** P x) packing existential witness and dependent invariant proof. |
| 15 | `idris2_idiomatic` | `dependent_pair_sigma` | `SigmaType` | **92%** [VERY_HIGH] | `Vect.idr:396` | Dependent pair (x : A ** P x) packing existential witness and dependent invariant proof. |
| 16 | `idris2_idiomatic` | `view_dependent_pattern_matching` | `DependentView` | **92%** [VERY_HIGH] | `Fin.idr:23` | Dependent view pattern matching (with (...) syntax) decomposing data into specialized forms. |
| 17 | `idris2_idiomatic` | `view_dependent_pattern_matching` | `DependentView` | **92%** [VERY_HIGH] | `Fin.idr:121` | Dependent view pattern matching (with (...) syntax) decomposing data into specialized forms. |
| 18 | `idris2_idiomatic` | `view_dependent_pattern_matching` | `DependentView` | **92%** [VERY_HIGH] | `Fin.idr:234` | Dependent view pattern matching (with (...) syntax) decomposing data into specialized forms. |
| 19 | `idris2_idiomatic` | `view_dependent_pattern_matching` | `DependentView` | **92%** [VERY_HIGH] | `Fin.idr:342` | Dependent view pattern matching (with (...) syntax) decomposing data into specialized forms. |
| 20 | `idris2_idiomatic` | `view_dependent_pattern_matching` | `DependentView` | **92%** [VERY_HIGH] | `Socket.idr:16` | Dependent view pattern matching (with (...) syntax) decomposing data into specialized forms. |
| 21 | `idris2_idiomatic` | `view_dependent_pattern_matching` | `DependentView` | **92%** [VERY_HIGH] | `Vect.idr:169` | Dependent view pattern matching (with (...) syntax) decomposing data into specialized forms. |
| 22 | `idris2_idiomatic` | `view_dependent_pattern_matching` | `DependentView` | **92%** [VERY_HIGH] | `Vect.idr:179` | Dependent view pattern matching (with (...) syntax) decomposing data into specialized forms. |
| 23 | `idris2_idiomatic` | `view_dependent_pattern_matching` | `DependentView` | **92%** [VERY_HIGH] | `Vect.idr:492` | Dependent view pattern matching (with (...) syntax) decomposing data into specialized forms. |
| 24 | `idris2_idiomatic` | `view_dependent_pattern_matching` | `DependentView` | **92%** [VERY_HIGH] | `Vect.idr:516` | Dependent view pattern matching (with (...) syntax) decomposing data into specialized forms. |
| 25 | `idris2_idiomatic` | `view_dependent_pattern_matching` | `DependentView` | **92%** [VERY_HIGH] | `Vect.idr:530` | Dependent view pattern matching (with (...) syntax) decomposing data into specialized forms. |
| 26 | `idris2_idiomatic` | `view_dependent_pattern_matching` | `DependentView` | **92%** [VERY_HIGH] | `Vect.idr:668` | Dependent view pattern matching (with (...) syntax) decomposing data into specialized forms. |
| 27 | `idris2_idiomatic` | `view_dependent_pattern_matching` | `DependentView` | **92%** [VERY_HIGH] | `Vect.idr:670` | Dependent view pattern matching (with (...) syntax) decomposing data into specialized forms. |
| 28 | `idris2_idiomatic` | `view_dependent_pattern_matching` | `DependentView` | **92%** [VERY_HIGH] | `Vect.idr:732` | Dependent view pattern matching (with (...) syntax) decomposing data into specialized forms. |
| 29 | `idris2_idiomatic` | `view_dependent_pattern_matching` | `DependentView` | **92%** [VERY_HIGH] | `Vect.idr:1010` | Dependent view pattern matching (with (...) syntax) decomposing data into specialized forms. |
| 30 | `idris2_idiomatic` | `view_dependent_pattern_matching` | `DependentView` | **92%** [VERY_HIGH] | `Vect.idr:1017` | Dependent view pattern matching (with (...) syntax) decomposing data into specialized forms. |
| 31 | `idris2_idiomatic` | `view_dependent_pattern_matching` | `DependentView` | **92%** [VERY_HIGH] | `Vect.idr:1021` | Dependent view pattern matching (with (...) syntax) decomposing data into specialized forms. |
| 32 | `idris2_idiomatic` | `decidable_property_proof` | `DecidableProof` | **95%** [VERY_HIGH] | `Fin.idr:201` | Constructive decidability proof (Dec (x = y) / DecEq) providing computational decision procedure. |
| 33 | `idris2_idiomatic` | `decidable_property_proof` | `DecidableProof` | **95%** [VERY_HIGH] | `Fin.idr:202` | Constructive decidability proof (Dec (x = y) / DecEq) providing computational decision procedure. |
| 34 | `idris2_idiomatic` | `decidable_property_proof` | `DecidableProof` | **95%** [VERY_HIGH] | `Fin.idr:286` | Constructive decidability proof (Dec (x = y) / DecEq) providing computational decision procedure. |
| 35 | `idris2_idiomatic` | `decidable_property_proof` | `DecidableProof` | **95%** [VERY_HIGH] | `Fin.idr:290` | Constructive decidability proof (Dec (x = y) / DecEq) providing computational decision procedure. |
| 36 | `idris2_idiomatic` | `decidable_property_proof` | `DecidableProof` | **95%** [VERY_HIGH] | `Fin.idr:291` | Constructive decidability proof (Dec (x = y) / DecEq) providing computational decision procedure. |
| 37 | `idris2_idiomatic` | `decidable_property_proof` | `DecidableProof` | **95%** [VERY_HIGH] | `Fin.idr:293` | Constructive decidability proof (Dec (x = y) / DecEq) providing computational decision procedure. |
| 38 | `idris2_idiomatic` | `decidable_property_proof` | `DecidableProof` | **95%** [VERY_HIGH] | `Fin.idr:294` | Constructive decidability proof (Dec (x = y) / DecEq) providing computational decision procedure. |
| 39 | `idris2_idiomatic` | `decidable_property_proof` | `DecidableProof` | **95%** [VERY_HIGH] | `Vect.idr:357` | Constructive decidability proof (Dec (x = y) / DecEq) providing computational decision procedure. |
| 40 | `idris2_idiomatic` | `decidable_property_proof` | `DecidableProof` | **95%** [VERY_HIGH] | `Vect.idr:358` | Constructive decidability proof (Dec (x = y) / DecEq) providing computational decision procedure. |
| 41 | `idris2_idiomatic` | `decidable_property_proof` | `DecidableProof` | **95%** [VERY_HIGH] | `Vect.idr:1011` | Constructive decidability proof (Dec (x = y) / DecEq) providing computational decision procedure. |
| 42 | `idris2_idiomatic` | `decidable_property_proof` | `DecidableProof` | **95%** [VERY_HIGH] | `Vect.idr:1012` | Constructive decidability proof (Dec (x = y) / DecEq) providing computational decision procedure. |
| 43 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Fin.idr:40` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 44 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Fin.idr:44` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 45 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Fin.idr:48` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 46 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Fin.idr:52` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 47 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Fin.idr:65` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 48 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Fin.idr:66` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 49 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Fin.idr:67` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 50 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Fin.idr:69` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 51 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Fin.idr:291` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 52 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Fin.idr:345` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 53 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Fin.idr:346` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 54 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Fin.idr:361` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 55 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Fin.idr:377` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 56 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Fin.idr:378` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 57 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Fin.idr:385` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 58 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Fin.idr:386` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 59 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Fin.idr:390` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 60 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Fin.idr:391` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 61 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:34` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 62 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:35` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 63 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:39` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 64 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:43` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 65 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:47` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 66 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:55` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 67 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:78` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 68 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:126` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 69 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:127` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 70 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:249` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 71 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:253` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 72 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:264` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 73 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:269` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 74 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:270` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 75 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:271` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 76 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:272` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 77 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:285` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 78 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:286` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 79 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:312` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 80 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:331` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 81 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:344` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 82 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:358` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 83 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:421` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 84 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:424` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 85 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:425` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 86 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:916` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 87 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:921` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 88 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:1011` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 89 | `idris2_idiomatic` | `propositional_equality_proof` | `EqualityWitness` | **95%** [VERY_HIGH] | `Vect.idr:1025` | Propositional equality proof witness (x = y / Refl / cong / sym / trans) demonstrating formal equivalence. |
| 90 | `creational` | `dependent_type_factory` | `take` | **92%** [VERY_HIGH] | `Vect.idr:112` | Factory pattern constructing verified dependently indexed data structures (e.g. replicate, generate). |
| 91 | `creational` | `dependent_type_factory` | `drop` | **92%** [VERY_HIGH] | `Vect.idr:118` | Factory pattern constructing verified dependently indexed data structures (e.g. replicate, generate). |
| 92 | `creational` | `dependent_type_factory` | `replicate` | **92%** [VERY_HIGH] | `Vect.idr:236` | Factory pattern constructing verified dependently indexed data structures (e.g. replicate, generate). |
| 93 | `creational` | `singleton_proof_witness` | `SingletonWitness` | **92%** [VERY_HIGH] | `Fin.idr:52` | Singleton value serving as canonical type-level proof witness (Refl, (), Unit). |
| 94 | `creational` | `singleton_proof_witness` | `SingletonWitness` | **92%** [VERY_HIGH] | `Fin.idr:65` | Singleton value serving as canonical type-level proof witness (Refl, (), Unit). |
| 95 | `creational` | `singleton_proof_witness` | `SingletonWitness` | **92%** [VERY_HIGH] | `Fin.idr:377` | Singleton value serving as canonical type-level proof witness (Refl, (), Unit). |
| 96 | `creational` | `singleton_proof_witness` | `SingletonWitness` | **92%** [VERY_HIGH] | `Fin.idr:390` | Singleton value serving as canonical type-level proof witness (Refl, (), Unit). |
| 97 | `creational` | `singleton_proof_witness` | `SingletonWitness` | **92%** [VERY_HIGH] | `Vect.idr:34` | Singleton value serving as canonical type-level proof witness (Refl, (), Unit). |
| 98 | `creational` | `singleton_proof_witness` | `SingletonWitness` | **92%** [VERY_HIGH] | `Vect.idr:39` | Singleton value serving as canonical type-level proof witness (Refl, (), Unit). |
| 99 | `creational` | `singleton_proof_witness` | `SingletonWitness` | **92%** [VERY_HIGH] | `Vect.idr:43` | Singleton value serving as canonical type-level proof witness (Refl, (), Unit). |
| 100 | `creational` | `singleton_proof_witness` | `SingletonWitness` | **92%** [VERY_HIGH] | `Vect.idr:55` | Singleton value serving as canonical type-level proof witness (Refl, (), Unit). |
| 101 | `creational` | `singleton_proof_witness` | `SingletonWitness` | **92%** [VERY_HIGH] | `Vect.idr:78` | Singleton value serving as canonical type-level proof witness (Refl, (), Unit). |
| 102 | `creational` | `singleton_proof_witness` | `SingletonWitness` | **92%** [VERY_HIGH] | `Vect.idr:264` | Singleton value serving as canonical type-level proof witness (Refl, (), Unit). |
| 103 | `creational` | `singleton_proof_witness` | `SingletonWitness` | **92%** [VERY_HIGH] | `Vect.idr:270` | Singleton value serving as canonical type-level proof witness (Refl, (), Unit). |
| 104 | `creational` | `singleton_proof_witness` | `SingletonWitness` | **92%** [VERY_HIGH] | `Vect.idr:271` | Singleton value serving as canonical type-level proof witness (Refl, (), Unit). |
| 105 | `creational` | `singleton_proof_witness` | `SingletonWitness` | **92%** [VERY_HIGH] | `Vect.idr:421` | Singleton value serving as canonical type-level proof witness (Refl, (), Unit). |
| 106 | `creational` | `singleton_proof_witness` | `SingletonWitness` | **92%** [VERY_HIGH] | `Vect.idr:916` | Singleton value serving as canonical type-level proof witness (Refl, (), Unit). |
| 107 | `creational` | `singleton_proof_witness` | `SingletonWitness` | **92%** [VERY_HIGH] | `Vect.idr:921` | Singleton value serving as canonical type-level proof witness (Refl, (), Unit). |
| 108 | `structural` | `interface_adapter` | `Injective FS` | **90%** [VERY_HIGH] | `Fin.idr:51` | Adapter pattern adapting foreign types to interfaces via implementation declarations. |
| 109 | `behavioral` | `iterator_traversable_pipeline` | `TraversablePipeline` | **90%** [VERY_HIGH] | `Socket.idr:260` | Higher-order iterator pipeline traversing dependent containers (traverse, for_, foldl). |
| 110 | `behavioral` | `iterator_traversable_pipeline` | `TraversablePipeline` | **90%** [VERY_HIGH] | `Socket.idr:285` | Higher-order iterator pipeline traversing dependent containers (traverse, for_, foldl). |
| 111 | `behavioral` | `iterator_traversable_pipeline` | `TraversablePipeline` | **90%** [VERY_HIGH] | `Vect.idr:430` | Higher-order iterator pipeline traversing dependent containers (traverse, for_, foldl). |
| 112 | `behavioral` | `iterator_traversable_pipeline` | `TraversablePipeline` | **90%** [VERY_HIGH] | `Vect.idr:431` | Higher-order iterator pipeline traversing dependent containers (traverse, for_, foldl). |
| 113 | `behavioral` | `iterator_traversable_pipeline` | `TraversablePipeline` | **90%** [VERY_HIGH] | `Vect.idr:432` | Higher-order iterator pipeline traversing dependent containers (traverse, for_, foldl). |
| 114 | `behavioral` | `iterator_traversable_pipeline` | `TraversablePipeline` | **90%** [VERY_HIGH] | `Vect.idr:437` | Higher-order iterator pipeline traversing dependent containers (traverse, for_, foldl). |
| 115 | `behavioral` | `iterator_traversable_pipeline` | `TraversablePipeline` | **90%** [VERY_HIGH] | `Vect.idr:470` | Higher-order iterator pipeline traversing dependent containers (traverse, for_, foldl). |
| 116 | `behavioral` | `iterator_traversable_pipeline` | `TraversablePipeline` | **90%** [VERY_HIGH] | `Vect.idr:476` | Higher-order iterator pipeline traversing dependent containers (traverse, for_, foldl). |
| 117 | `behavioral` | `iterator_traversable_pipeline` | `TraversablePipeline` | **90%** [VERY_HIGH] | `Vect.idr:502` | Higher-order iterator pipeline traversing dependent containers (traverse, for_, foldl). |
| 118 | `behavioral` | `iterator_traversable_pipeline` | `TraversablePipeline` | **90%** [VERY_HIGH] | `Vect.idr:947` | Higher-order iterator pipeline traversing dependent containers (traverse, for_, foldl). |
| 119 | `behavioral` | `iterator_traversable_pipeline` | `TraversablePipeline` | **90%** [VERY_HIGH] | `Vect.idr:980` | Higher-order iterator pipeline traversing dependent containers (traverse, for_, foldl). |
| 120 | `behavioral` | `iterator_traversable_pipeline` | `TraversablePipeline` | **90%** [VERY_HIGH] | `Vect.idr:981` | Higher-order iterator pipeline traversing dependent containers (traverse, for_, foldl). |
| 121 | `safety_hazards` | `unsafe_believe_me_hazard` | `believe_me` | **95%** [VERY_HIGH] | `Fin.idr:250` | Use of believe_me / idris_crash forging proof invariants without verification, risking segfaults. |
| 122 | `safety_hazards` | `unsafe_believe_me_hazard` | `believe_me` | **95%** [VERY_HIGH] | `Fin.idr:263` | Use of believe_me / idris_crash forging proof invariants without verification, risking segfaults. |
| 123 | `safety_hazards` | `unsafe_believe_me_hazard` | `believe_me` | **95%** [VERY_HIGH] | `Socket.idr:259` | Use of believe_me / idris_crash forging proof invariants without verification, risking segfaults. |
| 124 | `solid_principles` | `monolithic_module_srp` | `Data.Fin` | **85%** [VERY_HIGH] | `Fin.idr:1` | Module declaring excessive types, proofs, and functions (>20), violating Single Responsibility. |
| 125 | `solid_principles` | `monolithic_module_srp` | `Network.Socket` | **85%** [VERY_HIGH] | `Socket.idr:1` | Module declaring excessive types, proofs, and functions (>20), violating Single Responsibility. |
| 126 | `solid_principles` | `monolithic_module_srp` | `Data.Vect` | **85%** [VERY_HIGH] | `Vect.idr:1` | Module declaring excessive types, proofs, and functions (>20), violating Single Responsibility. |
