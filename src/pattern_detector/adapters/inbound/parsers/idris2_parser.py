import os
import re
from typing import List, Dict, Optional
from ....domain.code_model import (
    IdrisConstructor,
    IdrisData,
    IdrisInterface,
    IdrisImplementation,
    IdrisFunction,
    IdrisFile,
    CodeModel,
)
from ....ports.inbound.parser_port import IdrisParserPort


class RegexIdris2Parser(IdrisParserPort):
    """
    Robust single-pass parser for Idris 2 dependently typed syntax (.idr, .lidr).
    """

    def parse_file(self, file_path: str, content: str) -> IdrisFile:
        idris_file = IdrisFile(file_path=file_path, raw_content=content)

        # 1. Module name
        mod_m = re.search(r'^\s*module\s+([A-Za-z0-9_\.]+)', content, re.MULTILINE)
        if mod_m:
            idris_file.module_name = mod_m.group(1)

        # 2. Parse data declarations (data Name : Signature where ...)
        self._parse_data_declarations(content, idris_file)

        # 3. Parse interfaces (interface Name params where ...)
        self._parse_interfaces(content, idris_file)

        # 4. Parse implementations ([named] implementation Name params where ...)
        self._parse_implementations(content, idris_file)

        # 5. Parse functions & totality annotations
        self._parse_functions(content, idris_file)

        return idris_file

    def parse_code_model(self, paths: List[str]) -> CodeModel:
        model = CodeModel()
        valid_extensions = {".idr", ".lidr", ".ipkg"}
        for path in paths:
            if os.path.isfile(path):
                ext = os.path.splitext(path)[1].lower()
                if ext in valid_extensions or "package.ipkg" in path.lower():
                    try:
                        with open(path, "r", encoding="utf-8", errors="replace") as f:
                            content = f.read()
                        idris_file = self.parse_file(path, content)
                        model.add_file(idris_file)
                    except Exception:
                        pass
            elif os.path.isdir(path):
                for root, _, files in os.walk(path):
                    for file in files:
                        ext = os.path.splitext(file)[1].lower()
                        if ext in valid_extensions:
                            full_path = os.path.join(root, file)
                            try:
                                with open(full_path, "r", encoding="utf-8", errors="replace") as f:
                                    content = f.read()
                                idris_file = self.parse_file(full_path, content)
                                model.add_file(idris_file)
                            except Exception:
                                pass
        return model

    def _get_line_number(self, content: str, match_start: int) -> int:
        return content.count("\n", 0, match_start) + 1

    def _parse_data_declarations(self, content: str, idris_file: IdrisFile) -> None:
        data_pattern = re.compile(
            r'^\s*(?:export\s+|public\s+export\s+)?data\s+([A-Z][a-zA-Z0-9_]*)\s*(?::\s*([^=\n]+?))?(?:\s+where|\s*=)',
            re.MULTILINE,
        )

        for m in data_pattern.finditer(content):
            data_name = m.group(1)
            type_sig = (m.group(2) or "").strip()
            line_num = self._get_line_number(content, m.start())

            is_dependent = any(k in type_sig for k in ["Nat ->", "Fin ", "Vect ", "Type ->", "-> Type"])
            is_gadt = "where" in m.group(0)

            idris_file.data_types.append(
                IdrisData(
                    name=data_name,
                    type_params=type_sig,
                    is_gadt=is_gadt,
                    is_dependent=is_dependent,
                    line_number=line_num,
                )
            )

    def _parse_interfaces(self, content: str, idris_file: IdrisFile) -> None:
        iface_pattern = re.compile(
            r'^\s*(?:export\s+|public\s+export\s+)?interface\s+([A-Z][a-zA-Z0-9_]*)\s+([^w\n]+?)\s+where',
            re.MULTILINE,
        )

        for m in iface_pattern.finditer(content):
            iface_name = m.group(1)
            params = m.group(2).strip()
            line_num = self._get_line_number(content, m.start())

            # Find method lines inside interface block (indented lines after interface)
            methods: List[str] = []
            block_start = m.end()
            lines = content[block_start:].splitlines()
            for line in lines:
                if line.startswith("  ") and ":" in line and not line.strip().startswith("--"):
                    methods.append(line.split(":")[0].strip())
                elif line and not line.startswith(" ") and not line.startswith("\t"):
                    break

            idris_file.interfaces.append(
                IdrisInterface(
                    name=iface_name,
                    type_params=params,
                    methods=methods,
                    line_number=line_num,
                )
            )

    def _parse_implementations(self, content: str, idris_file: IdrisFile) -> None:
        impl_pattern = re.compile(
            r'^\s*(?:export\s+|public\s+export\s+)?(?:\[([a-zA-Z0-9_]+)\]\s+)?(?:implementation\s+|Implementation\s+)?(?:(?:[A-Z][a-zA-Z0-9_]*\s+[a-z]\s*=>\s*)?[A-Z][a-zA-Z0-9_]*\s+)+([A-Z][a-zA-Z0-9_]*)\s+where',
            re.MULTILINE,
        )

        simple_impl_pattern = re.compile(
            r'^\s*(?:\[([a-zA-Z0-9_]+)\]\s+)?(?:implementation\s+|Implementation\s+)?([A-Z][a-zA-Z0-9_]*)\s+([A-Z][a-zA-Z0-9_]*)\s+where',
            re.MULTILINE,
        )

        for m in simple_impl_pattern.finditer(content):
            named = m.group(1)
            iface = m.group(2)
            target = m.group(3)
            line_num = self._get_line_number(content, m.start())

            methods: List[str] = []
            block_start = m.end()
            lines = content[block_start:].splitlines()
            for line in lines:
                if line.startswith("  ") and "=" in line and not line.strip().startswith("--"):
                    methods.append(line.strip())
                elif line and not line.startswith(" ") and not line.startswith("\t"):
                    break

            idris_file.implementations.append(
                IdrisImplementation(
                    interface_name=iface,
                    target_type=target,
                    named_impl=named,
                    methods=methods,
                    line_number=line_num,
                )
            )

    def _parse_functions(self, content: str, idris_file: IdrisFile) -> None:
        fn_sig_pattern = re.compile(
            r'^(?:(%total|%partial|%covering)\s*\n)?\s*(?:export\s+|public\s+export\s+)?([a-z][a-zA-Z0-9_]*)\s*:\s*([^\n=]+)',
            re.MULTILINE,
        )

        for m in fn_sig_pattern.finditer(content):
            pragma = m.group(1) or ""
            fn_name = m.group(2)
            sig = m.group(3).strip()
            line_num = self._get_line_number(content, m.start())

            is_total = "%total" in pragma or "%covering" in pragma or "%total" in content[:m.start()]
            is_partial = "%partial" in pragma

            has_linear = bool(re.search(r'\(\s*1\s+[a-zA-Z0-9_]+', sig))
            has_erased = bool(re.search(r'\(\s*0\s+[a-zA-Z0-9_]+', sig))

            idris_file.functions.append(
                IdrisFunction(
                    name=fn_name,
                    type_signature=sig,
                    is_total=is_total,
                    is_partial=is_partial,
                    has_linear_params=has_linear,
                    has_erased_params=has_erased,
                    line_number=line_num,
                )
            )
