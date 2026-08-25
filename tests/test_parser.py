import pytest
from pattern_detector.adapters.inbound.parsers.idris2_parser import RegexIdris2Parser


SAMPLE_IDRIS2_CODE = """
module Network.Protocol.Verified

import Data.Vect

export
data State : Step -> Type where
  Init : State Start
  Open : (1 handle : FileHandle) -> State Running
  Done : State Finished

public export
interface Serializable a where
  serialize : a -> String
  deserialize : String -> Maybe a

[JsonFormat] Serializable User where
  serialize u = "{}"
  deserialize s = Nothing

%total
public export
safeHead : Vect (S n) a -> a
safeHead (x :: xs) = x

%total
openSession : (1 cap : Capability) -> (0 p : Port) -> IO ()
openSession cap p = pure ()

%partial
unsafeLoop : Int -> Int
unsafeLoop x = unsafeLoop (x + 1)
"""


def test_regex_idris2_parser():
    parser = RegexIdris2Parser()
    file_ast = parser.parse_file("Network/Protocol/Verified.idr", SAMPLE_IDRIS2_CODE)

    assert file_ast.module_name == "Network.Protocol.Verified"

    # Data types
    assert len(file_ast.data_types) == 1
    d = file_ast.data_types[0]
    assert d.name == "State"
    assert d.is_gadt is True
    assert d.is_dependent is True

    # Interfaces
    assert len(file_ast.interfaces) == 1
    iface = file_ast.interfaces[0]
    assert iface.name == "Serializable"
    assert iface.method_count == 2

    # Implementations
    assert len(file_ast.implementations) == 1
    impl = file_ast.implementations[0]
    assert impl.interface_name == "Serializable"
    assert impl.target_type == "User"
    assert impl.named_impl == "JsonFormat"

    # Functions
    fn_names = [f.name for f in file_ast.functions]
    assert "safeHead" in fn_names
    assert "openSession" in fn_names
    assert "unsafeLoop" in fn_names

    head_fn = next(f for f in file_ast.functions if f.name == "safeHead")
    assert head_fn.is_total is True

    session_fn = next(f for f in file_ast.functions if f.name == "openSession")
    assert session_fn.has_linear_params is True
    assert session_fn.has_erased_params is True

    loop_fn = next(f for f in file_ast.functions if f.name == "unsafeLoop")
    assert loop_fn.is_partial is True
