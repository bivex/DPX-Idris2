module Verified.Financial.Protocol

import Data.Vect

-- 1. Dependent Type Family
export
data Vect : Nat -> Type -> Type where
  Nil  : Vect Z a
  (::) : a -> Vect n a -> Vect (S n) a

-- 2. First-Class Type Computation Function
export
BalanceMatrix : Nat -> Nat -> Type
BalanceMatrix rows cols = Vect rows (Vect cols Double)

-- 3. State-Level Verification Steps
public export
data ProtocolState = Idle | Authenticated | TransactionPending | Settled

-- 4. Linear State Machine Protocol
export
data Session : ProtocolState -> Type where
  NewSession : Session Idle
  AuthSession : (0 user : String) -> Session Authenticated
  TxSession   : (amount : Double) -> Session TransactionPending
  Closed      : Session Settled

-- 5. Linear Capability Token
export
data Capability : Type where
  Token : (1 handle : Int) -> Capability

-- 6. Interface and Named Implementations
public export
interface Auditable a where
  auditLog : a -> String

[JsonAudit] Auditable (Session s) where
  auditLog _ = "{\"event\": \"state_transition\"}"

-- 7. Dependent Pair (Sigma Type)
export
findPositiveBalance : (n : Nat) -> Vect n Double -> Maybe (m : Nat ** Vect m Double)
findPositiveBalance Z Nil = Nothing
findPositiveBalance (S k) (x :: xs) = Just (S k ** x :: xs)

-- 8. Constructive Decidability & Propositional Equality
%total
export
checkSettlePermitted : (s : ProtocolState) -> (target : ProtocolState) -> Dec (s = target)
checkSettlePermitted s target = case s of
  Settled => Yes Refl
  _       => No (\case Refl impossible)

-- 9. Dependent View Pattern Matching
%total
export
inspectBalanceVector : Vect n Double -> String
inspectBalanceVector xs with (xs)
  inspectBalanceVector xs | [] = "Empty balance sheet"
  inspectBalanceVector xs | (y :: ys) = "Active balance sheet"

-- 10. Total Verified Transition Function (Total FSM)
%total
export
stepTransition : (1 sess : Session Authenticated) -> (1 cap : Capability) -> Session TransactionPending
stepTransition sess cap = TxSession 1000.0

-- 11. Creational Dependent Type Factory
%total
export
generateBalances : (n : Nat) -> Double -> Vect n Double
generateBalances Z val = Nil
generateBalances (S k) val = val :: generateBalances k val

-- 12. Verification & Safety Hazards Demonstration
%partial
export
unsafeTransactionBypass : Double -> Double
unsafeTransactionBypass amt = believe_me amt

export
unsafePurityBreach : IO ()
unsafePurityBreach = do
  let val = prim__unsafePerformIO (pure 42)
  pure ()
