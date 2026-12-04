from typing import Dict
from enum import Enum

class Kind(Enum):
    STATIC = "static"
    FIELD = "field"
    ARG = "arg"
    VAR = "var"
    NONE = "none"

class Symbol:
    def __init__(self, name: str, type: str, kind: Kind, index: int):
        self.name = name
        self.type = type
        self.kind = kind
        self.index = index

    def __str__(self):
        return f"Symbol(name={self.name}, type={self.type}, kind={self.kind}, index={self.index})"

class SymbolTable:
    def __init__(self):
        self.symbol_table: Dict[str, Symbol] = {}

    def reset(self):
        self.symbol_table: Dict[str, Symbol] = {}

    def __contains__(self, name: str) -> bool:
        return name in self.symbol_table

    def define(self, name: str, type: str, kind: Kind):
        self.symbol_table[name] = Symbol(name, type, kind, self.var_count(kind))

    def var_count(self, kind: Kind):
        return sum(1 for s in self.symbol_table.values() if s.kind == kind)
    
    def type_of(self, name: str) -> str:
        return self.symbol_table[name].type
    
    def kind_of(self, name: str) -> Kind:
        return self.symbol_table[name].kind
    
    def index_of(self, name: str) -> int:
        return self.symbol_table[name].index