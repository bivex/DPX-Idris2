from abc import ABC, abstractmethod
from typing import List
from ...domain.code_model import IdrisFile, CodeModel


class IdrisParserPort(ABC):
    @abstractmethod
    def parse_file(self, file_path: str, content: str) -> IdrisFile:
        pass

    @abstractmethod
    def parse_code_model(self, paths: List[str]) -> CodeModel:
        pass
