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
                if not line:
                    continue
                self.input_lines.append(line.strip())

    def split_by_symbol(self, s: str) -> None:
        if len(s) == 1:
            self.tokens.append(s)
            return

        for sym in SYMBOLS:
            if sym in s:
                before, match, after = s.partition(sym)
                # Filter out empty strings (e.g., if symbol is at the start or end)
                [self.split_by_symbol(part) for part in (before, match, after) if part]
                return
        
        self.tokens.append(s)

    def load_token(self) -> None:
        for line in self.input_lines:
            splited_tokens = line.split()
            if len(splited_tokens) > 1:
                [self.split_by_symbol(t) for t in splited_tokens]
            else:
                self.split_by_symbol(splited_tokens[0])

    def has_more_token(self) -> bool:
        return not self.token_index == len(self.tokens)


    def advance(self) -> None:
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
        elif self.current_token and re.fullmatch(STR_CONST_PATTERN, self.current_token):
            return TokenType.STRING_CONST.value
        elif self.is_valid_identifier():
            return TokenType.IDENTIFIER.value
        else:
            raise ValueError("Unidentifiable Token Type.")
        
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
        text = "" if not self.current_token else self.current_token
        matches = re.findall(STR_CONST_PATTERN, text)
        return matches[0]
    