from dataclasses import dataclass, field
from typing import List, Dict, Optional, Any
from .value_objects import SourceLocation


@dataclass
class IdrisConstructor:
    name: str
    type_signature: str = ""
    line_number: int = 1


@dataclass
class IdrisData:
    name: str
    type_params: str = ""
    constructors: List[IdrisConstructor] = field(default_factory=list)
    is_gadt: bool = False
    is_dependent: bool = False
    line_number: int = 1


@dataclass
class IdrisInterface:
    name: str
    type_params: str = ""
    methods: List[str] = field(default_factory=list)
    line_number: int = 1

    @property
    def method_count(self) -> int:
        return len(self.methods)


@dataclass
class IdrisImplementation:
    interface_name: str
    target_type: str = ""
    named_impl: Optional[str] = None
    methods: List[str] = field(default_factory=list)
    line_number: int = 1


@dataclass
class IdrisFunction:
    name: str
    type_signature: str = ""
    is_total: bool = False
    is_partial: bool = False
    has_linear_params: bool = False
    has_erased_params: bool = False
    raw_body: str = ""
    line_number: int = 1


@dataclass
class IdrisFile:
    file_path: str
    raw_content: str
    module_name: str = ""
    data_types: List[IdrisData] = field(default_factory=list)
    interfaces: List[IdrisInterface] = field(default_factory=list)
    implementations: List[IdrisImplementation] = field(default_factory=list)
    functions: List[IdrisFunction] = field(default_factory=list)
    proof_count: int = 0


@dataclass
class CodeModel:
    files: List[IdrisFile] = field(default_factory=list)
    data_index: Dict[str, IdrisData] = field(default_factory=dict)
    interface_index: Dict[str, IdrisInterface] = field(default_factory=dict)
    function_index: Dict[str, IdrisFunction] = field(default_factory=dict)

    def add_file(self, file: IdrisFile) -> None:
        self.files.append(file)
        for d in file.data_types:
            self.data_index[d.name.lower()] = d
        for iface in file.interfaces:
            self.interface_index[iface.name.lower()] = iface
        for fn in file.functions:
            self.function_index[fn.name.lower()] = fn

    def get_data(self, name: str) -> Optional[IdrisData]:
        return self.data_index.get(name.lower())

    def get_interface(self, name: str) -> Optional[IdrisInterface]:
        return self.interface_index.get(name.lower())

    def get_function(self, name: str) -> Optional[IdrisFunction]:
        return self.function_index.get(name.lower())
