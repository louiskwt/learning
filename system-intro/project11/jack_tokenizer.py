from typing import NewType 
from pathlib import Path
from ast_nodes import Keyword, TokenType 
import re

CHAR_TYPE = NewType("CHAR_TYPE", str)
SYMBOLS = ["{", "}", "(", ")", "[", "]", ".", ",", ";", "+", "-", "*", "/", "&", "|", ">", "<", "=", "~"]
STR_CONST_PATTERN = r'"[^"\n]*"'

class JacKTokenizer():

    def __init__(self, file: Path) -> None:
        self.current_token = None
        self.token_index = 0
        self.input_lines = []
        self.tokens = []
        self.current_token_type = None
        self.load_file(file)
        self.load_token()

    def load_file(self, file: Path) -> None:
        with open(file, 'r') as f: 
            lines = f.readlines()
            for line in lines:
                line = line.strip()
                if "//" in line:
                    line = line.split("//")[0]
                if "/**" in line:
                    line = line.split("/**")[0]
                if not line or line[0] == "*" or "*/" in line:
                    continue
                self.input_lines.append(line.strip())


    def load_token(self) -> None:
        for line in self.input_lines:
            i = 0
            while i < len(line):
                ch = line[i]

                if ch.isspace():
                    i += 1
                    continue

                if ch == '"':
                    j = i + 1
                    while j < len(line) and line[j] != '"':
                        j += 1
                    if j >= len(line):
                        raise ValueError("Unterminated string constant")
                    
                    self.tokens.append(line[i:j+1])
                    i = j + 1
                    continue

                if ch in SYMBOLS:
                    self.tokens.append(ch)
                    i += 1
                    continue

                start = i
                while i < len(line) and not line[i].isspace() and line[i] not in SYMBOLS:
                    i += 1
                self.tokens.append(line[start:i])

    def has_more_token(self) -> bool:
        return not self.token_index == len(self.tokens)


    def advance(self) -> None:
        if self.token_index >= len(self.tokens):
            self.current_token = None
            self.current_token_type = None
            return
        self.current_token = self.tokens[self.token_index]
        self.current_token_type = self.token_type()
        self.token_index += 1

    def is_keyword(self) -> bool:
        try:
            Keyword(self.current_token)
            return True
        except ValueError:
            return False

    def is_valid_int(self) -> bool:
        if self.current_token:
            return self.current_token.isdigit()
        else:
            return False

    def is_valid_identifier(self) -> bool:
        pattern = r'^[a-zA-Z_][a-zA-Z0-9_]*$'
        if not self.current_token:
            return False
        return bool(re.fullmatch(pattern, self.current_token))
    
    def token_type(self) -> str:
        if self.is_keyword():
            return TokenType.KEYWORD.value
        elif self.is_valid_int():
            # if self.current_token and 0 <= int(self.current_token) <= 32767:
            #     raise ValueError("INT_CONST is out of range")
            return TokenType.INT_CONST.value
        elif self.current_token in SYMBOLS:
            return TokenType.SYMBOL.value
        elif self.is_valid_identifier():
            return TokenType.IDENTIFIER.value
        elif self.current_token and re.match(STR_CONST_PATTERN, self.current_token):
            return TokenType.STRING_CONST.value
        else:
            raise ValueError(f"Unidentifiable Token Type: {self.current_token}")
        
    def keyWord(self) -> Keyword:
        return Keyword(self.current_token)

    def symbol(self) -> CHAR_TYPE:
        if not self.current_token or len(self.current_token) > 1:
            raise ValueError("Symbol must be a single character.")
        return self.current_token


    def identifier(self) -> str:
        return self.current_token if self.current_token else ""


    def int_val(self) -> int:
        if self.current_token:
            return int(self.current_token)
        else:
            return -32768 
    
    def string_val(self) -> str:
        if not self.current_token:
            return ""
        return self.current_token[1:len(self.current_token) - 1]

    def lookahead(self) -> str | None:
        return self.tokens[self.token_index] if self.token_index < len(self.tokens) else None