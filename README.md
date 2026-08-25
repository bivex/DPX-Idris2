# 📐 DPX-Idris2: Architectural Pattern & Static Analysis Engine for Idris 2 & Dependent Types

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![Architecture: Hexagonal DDD](https://img.shields.io/badge/Architecture-Hexagonal%20DDD-green.svg)](https://en.wikipedia.org/wiki/Hexagonal_architecture_(software))
[![Patterns: 40 Rules](https://img.shields.io/badge/Patterns-40%20Rules-purple.svg)](#-supported-patterns--verification-hazards-catalog)

**DPX-Idris2** is a high-performance static analysis and architectural pattern detection engine for **Idris 2 & Dependently Typed Systems** (`.idr`, `.lidr`, `ipkg`).

Built with **Hexagonal Clean Architecture (DDD)**, DPX-Idris2 detects Quantitative Type Theory (QTT) linear resource protocols, dependent type families (`Vect`, `Fin`), totality guarantees, first-class proofs (`Refl`, `Dec`), GoF patterns in dependent types, and safety/verification hazards (`believe_me`, `%partial`, linear resource leaks).

---

## 🏛️ Architecture & Design Philosophy

DPX-Idris2 follows Domain-Driven Design and Ports & Adapters (Hexagonal) architecture:

```
src/pattern_detector/
├── domain/                      # Core domain entities & invariants (Zero external dependencies)
│   ├── code_model.py            # AST/Code Model (IdrisData, IdrisInterface, IdrisImpl, IdrisFunction, IdrisFile)
│   ├── detection.py             # Detection & DetectionReport aggregates
│   ├── pattern.py               # 40 Pattern catalog definitions & weights
│   ├── value_objects.py         # Confidence, SourceLocation, PatternCategory, PatternType
│   └── rules/                   # 40 Pattern Detection Rules
│       ├── idiomatic_rules.py   # Dependent Families, QTT Multiplicities (0/1/w), Totality, Dependent Pairs, Views
│       ├── protocol_rules.py    # Linear State Machines, Capability Tokens, Named Implementations, Elaboration Macros
│       ├── creational_rules.py  # Dependent Type Factories, Proof Witnesses, Type-Level Builders
│       ├── structural_rules.py  # Interface Adapters, Typeclass Decorators, Dependent Optics & Lenses
│       ├── behavioral_rules.py  # Proof-Carrying Commands, Type-Driven Strategies, Dependent Observers, Total FSMs
│       ├── safety_rules.py      # Partial Function Hazards, believe_me Bypass, Linear Resource Leaks, unsafePerformIO
│       └── solid_principles_rules.py # Monolithic Modules, Fat Interface Segregation, Dependent Subtyping
├── ports/                       # Interfaces defining domain boundaries
│   ├── inbound/                 # ParserPort, PatternDetectorPort
│   └── outbound/                # ExporterPort (HTML, JSON, Markdown, SARIF)
├── adapters/                    # Concrete technology implementations
│   ├── inbound/
│   │   ├── parsers/             # RegexIdris2Parser (Single-pass Idris 2 parser)
│   │   ├── detectors/           # Idris2PatternDetector engine
│   │   └── cli/                 # Typer & Rich interactive CLI
│   └── outbound/
│       └── exporters/           # Interactive HTML HUD, SARIF v2.1.0, JSON, Markdown
└── application/
    └── scan_service.py          # Orchestration service
```

---

## 🔍 Supported Patterns & Verification Hazards Catalog (40 Rules)

| Category | Pattern Type | Target / Construct | Default Weight | Description |
|---|---|---|:---:|---|
| **Idris2 Idiomatic** | `dependent_type_family` | `data Vect : Nat -> Type -> Type` | 95% | Indexed dependent type family enforcing compile-time invariants |
| | `quantitative_type_theory_qtt` | `(0 x : a) / (1 x : a)` | 95% | QTT multiplicities (0 erased proofs, 1 linear resource tracking) |
| | `total_function_guarantee` | `%total / covering` | 95% | Totality assertion guaranteeing termination and coverage |
| | `dependent_pair_sigma` | `(n : Nat ** Vect n a)` | 92% | Dependent pair (Sigma type / DPair) existential quantification |
| | `view_dependent_pattern_matching`| `with (snocList xs)` | 92% | Dependent view pattern matching decomposing data into specialized forms |
| | `decidable_property_proof` | `Dec (x = y) / DecEq` | 95% | Constructive decidability proof providing witness or refutation |
| | `propositional_equality_proof`| `x = y / Refl / cong` | 95% | Propositional equality witness with congruence and transitivity proofs |
| | `first_class_type_function` | `fn : Nat -> Type` | 92% | Functions computing types as first-class values at compile time |
| **Linear Protocols & Resources** | `linear_state_machine_protocol`| `State : Step -> Type` | 95% | Linear type-level protocol enforcing valid state transitions |
| | `linear_resource_capability` | `(1 cap : Capability)` | 95% | 1-multiplicity capability token preventing resource double-free / leaks |
| | `named_interface_implementation`| `[NamedImpl] Interface T` | 92% | Explicit named interface implementation resolving instance ambiguity |
| | `elaboration_script_macro` | `%macro / Elab` | 90% | Metaprogramming elaboration macro synthesizing code at elaboration time |
| **GoF Creational** | `dependent_type_factory` | `createVect : (n : Nat) -> ...`| 92% | Factory pattern instantiating dependently indexed data structures |
| | `singleton_proof_witness` | `Refl / () / Unit` | 92% | Singleton value serving as canonical type-level proof witness |
| | `type_level_builder` | `Builder : (fields : List) -> Type`| 90% | Type-level builder pattern tracking mandatory initialized fields |
| **GoF Structural** | `interface_adapter` | `implementation Interface B` | 90% | Adapter pattern adapting foreign interfaces via typeclass instances |
| | `typeclass_decorator` | `(Interface a) => Interface (Dec a)`| 90% | Decorator pattern augmenting interfaces with additional capabilities |
| | `dependent_optics_lens` | `Lens' Record a` | 92% | Dependent optics and lenses providing compositional record traversal |
| | `dependent_proxy_wrapper` | `data Proxy : (t : k) -> Type` | 90% | Proxy type conveying type-level tags without runtime overhead |
| **GoF Behavioral** | `proof_carrying_command` | `data Command : State -> State -> Type`| 95% | Command pattern carrying proofs of valid state transitions |
| | `type_driven_strategy` | `Strategy : (opt : Mode) -> Type`| 92% | Strategy pattern selecting algorithms driven by compile-time type flags |
| | `dependent_observer_notifier`| `Handler : Event e -> IO ()` | 90% | Observer pattern with typed event listener registrations |
| | `total_finite_state_machine` | `step : (s : S) -> (1 e : E) -> S`| 95% | Total verified state machine guaranteeing exhaustive event handling |
| | `iterator_traversable_pipeline`| `traverse / for_` | 90% | Higher-order iterator pipeline traversing dependent containers |
| | `memento_typed_snapshot` | `Snapshot : (s : State) -> Type`| 90% | Memento pattern storing verified snapshots of protocol states |
| **Safety & Verification Hazards** | `unsafe_believe_me_hazard` | `believe_me / idris_crash` | 95% | Escape hatch forging proof invariants, risking runtime crashes / segfaults |
| | `partial_function_hazard` | `%partial` | 92% | Explicit partiality annotation risking non-termination or unhandled cases |
| | `unsafe_perform_io_hazard` | `prim__unsafePerformIO` | 95% | Unsafe IO execution breaking purity and equational reasoning |
| | `ignored_linear_resource_hazard`| Discarded `(1 res : Resource)` | 95% | Dropping linear resource without proper consumption, causing memory leaks |
| | `unbound_erased_runtime_use_hazard`| Runtime match on `0` multiplicity| 90% | Attempting to pattern-match on erased proof variable at runtime |
| | `non_exhaustive_pattern_hazard`| Incomplete pattern match | 92% | Missing cases in pattern match failing totality verification |
| **SOLID Principles in Dependent Types** | `monolithic_module_srp` | Module > 15 declarations | 85% | Monolithic module violating SRP; decompose proofs and types |
| | `fat_interface_isp` | Interface > 6 methods | 85% | Fat interface violating ISP; decompose into granular composable interfaces |
| | `dependent_subtyping_lsp` | Invariant-breaking implementation| 88% | Implementation violating interface algebraic laws |

---

## ⚡ Installation & CLI Usage

```bash
# Clone repository
git clone https://github.com/bivex/DPX-Idris2.git
cd DPX-Idris2

# Install dependencies
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

### 🚀 Running Analysis

```bash
# 1. Quick scan on Idris 2 codebases
dpx-idris2 scan src/

# 2. Export Full Interactive HTML HUD + SARIF + JSON + Markdown
dpx-idris2 scan src/ \
    -H reports/dpx_idris2_hud.html \
    -J reports/dpx_idris2_findings.json \
    -M reports/dpx_idris2_report.md \
    -S reports/dpx_idris2_report.sarif

# 3. View 40 supported pattern catalog
dpx-idris2 catalog
```

---

---

## 🌐 The DPX Multi-Language Static Analysis Family (33 Languages)

| # | Language | Repository | Ecosystem & Focus |
|:---:|---|---|---|
| 1 | **Ada** | [`bivex/DPX-Ada`](https://github.com/bivex/DPX-Ada) | Ada 2012/2022, SPARK Contracts, Ravenscar Tasking, DO-178C Safety |
| 2 | **Clojure** | [`bivex/DPX`](https://github.com/bivex/DPX) | Lisp S-Expressions, Protocols, Multimethods |
| 3 | **C** | [`bivex/DPX-C`](https://github.com/bivex/DPX-C) | Memory Safety, Struct VTables, Idiomatic C11/C23 |
| 4 | **Cairo** | [`bivex/DPX-Cairo`](https://github.com/bivex/DPX-Cairo) | Starknet Smart Contracts, ZK-Rollup Invariants |
| 5 | **C++** | [`bivex/DPX-Cpp`](https://github.com/bivex/DPX-Cpp) | RAII, CRTP, Concepts, Modern C++20/23 |
| 6 | **C#** | [`bivex/DPX-CSharp`](https://github.com/bivex/DPX-CSharp) | .NET 9, Roslyn AST, Linq, Records |
| 7 | **Dart** | [`bivex/DPX-Dart`](https://github.com/bivex/DPX-Dart) | Dart 3.x, Flutter, BLoC, Riverpod, Isolates |
| 8 | **Elixir** | [`bivex/DPX-Elixir`](https://github.com/bivex/DPX-Elixir) | BEAM OTP, GenServer, Supervisors |
| 9 | **Erlang** | [`bivex/DPX-Erlang`](https://github.com/bivex/DPX-Erlang) | Fault Tolerance, Actor Model, OTP Behaviors |
| 10 | **Gleam** | [`bivex/DPX-Gleam`](https://github.com/bivex/DPX-Gleam) | Type-Safe BEAM, Actor Concurrency |
| 11 | **Go** | [`bivex/DPX-Go`](https://github.com/bivex/DPX-Go) | Goroutines, Channels, Composition, Interfaces |
| 12 | **Haskell** | [`bivex/DPX-Haskell`](https://github.com/bivex/DPX-Haskell) | Pure Functional, Monads, Typeclasses, Arrows |
| 13 | **Huff** | [`bivex/DPX-Huff`](https://github.com/bivex/DPX-Huff) | Low-Level EVM Bytecode & Opcodes |
| 14 | **Idris 2** | [`bivex/DPX-Idris2`](https://github.com/bivex/DPX-Idris2) | Dependent Types, QTT Linear Protocols, Totality, Proofs |
| 15 | **Java** | [`bivex/DPX-Java`](https://github.com/bivex/DPX-Java) | Spring Boot, Enterprise Java, JVM Invariants |
| 16 | **Julia** | [`bivex/DPX-Julia`](https://github.com/bivex/DPX-Julia) | Multiple Dispatch, Scientific Computing |
| 17 | **Kotlin** | [`bivex/DPX-Kotlin`](https://github.com/bivex/DPX-Kotlin) | Coroutines, Multiplatform, Functional DSLs |
| 18 | **Lua** | [`bivex/DPX-Lua`](https://github.com/bivex/DPX-Lua) | Metatables, Coroutines, LuaJIT, Neovim |
| 19 | **Mojo** | [`bivex/DPX-Mojo`](https://github.com/bivex/DPX-Mojo) | SIMD Hardware, Memory Lifetimes, AI Systems |
| 20 | **Move** | [`bivex/DPX-Move`](https://github.com/bivex/DPX-Move) | Aptos & Sui Resource Safety, Linear Types |
| 21 | **OCaml** | [`bivex/DPX-OCaml`](https://github.com/bivex/DPX-OCaml) | Algebraic Data Types, Functors, Polymorphism |
| 22 | **PHP** | [`bivex/DPX-Php`](https://github.com/bivex/DPX-Php) | Modern PHP 8.4, Attributes, Traits, Laravel |
| 23 | **Prolog** | [`bivex/DPX-Prolog`](https://github.com/bivex/DPX-Prolog) | ISO Prolog, SWI-Prolog, DCG, CLP(FD/R/Q), CHR, Meta-Interpreters |
| 24 | **Puppet** | [`bivex/DPX-Puppet`](https://github.com/bivex/DPX-Puppet) | Puppet DSL, Roles/Profiles, IaC Security, Hiera |
| 25 | **Python** | [`bivex/DPX-Py`](https://github.com/bivex/DPX-Py) | Metaprogramming, Protocols, Hexagonal DDD |
| 26 | **Ruby** | [`bivex/DPX-Ruby`](https://github.com/bivex/DPX-Ruby) | Ruby 3.x, Rails, Metaprogramming, Dry-RB, Security |
| 27 | **Rust** | [`bivex/DPX-Rust`](https://github.com/bivex/DPX-Rust) | Zero-Cost Abstractions, Borrow Checker, Traits |
| 28 | **Solidity** | [`bivex/DPX-Solidity`](https://github.com/bivex/DPX-Solidity) | DeFi Security, Reentrancy, EVM Yul/Assembly |
| 29 | **SQL** | [`bivex/DPX-SQL`](https://github.com/bivex/DPX-SQL) | PostgreSQL, MySQL, SQLite, T-SQL, PL/SQL |
| 30 | **Swift** | [`bivex/DPX-Swift`](https://github.com/bivex/DPX-Swift) | Protocol-Oriented Programming, Actors |
| 31 | **TypeScript** | [`bivex/DPX-TypeScript`](https://github.com/bivex/DPX-TypeScript) | Generics, Conditional Types, Clean Architecture |
| 32 | **Yul** | [`bivex/DPX-Yul`](https://github.com/bivex/DPX-Yul) | EVM Intermediate Representation Optimization |
| 33 | **Zig** | [`bivex/DPX-Zig`](https://github.com/bivex/DPX-Zig) | Comptime, Manual Memory Allocators, C ABI |

---

## 📄 License

Distributed under the MIT License. See [LICENSE](LICENSE) for details.
