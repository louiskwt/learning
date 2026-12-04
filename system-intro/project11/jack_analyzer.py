#!/usr/bin/env python
import sys
from pathlib import Path
from ast_nodes import TokenType
from compilation_engine import XML_EXT, ACCEPTED_EXT, JackCompiler
from jack_tokenizer import JacKTokenizer

def format_token(str):
    ESCAPE_SEQUENCES = {
        "<": "&lt;",
        ">": "&gt;",
        "&": "&amp;",
        '"': "&quot;"
    }
    
    return ESCAPE_SEQUENCES[str] if str in ESCAPE_SEQUENCES.keys() else str


def generate_tokens_xml(parent_path: Path, file: Path) -> None:
    output_file_path = parent_path / f"test_{file.stem}T{XML_EXT}"
    with open(output_file_path, "w") as o:
        o.write("<tokens>\n")
        tokenizer = JacKTokenizer(file)

        while tokenizer.has_more_token():
            tokenizer.advance()
            formatted_token = format_token(tokenizer.current_token)
            if tokenizer.current_token_type == TokenType.STRING_CONST.value:
                formatted_token = tokenizer.string_val()
            o.write(f"<{tokenizer.current_token_type}> {formatted_token} </{tokenizer.current_token_type}>\n")

        o.write("</tokens>\n")


def generate_parse_xml(file: Path) -> None:
    # mode="xml" (default): token/structure XML + <symInfo> annotations
    JackCompiler(file, mode="xml").compileClass()

if len(sys.argv) != 2:
    print("Usage: jack_analyzer.py <file_name | file_dir>")
    sys.exit(1)


if __name__ == "__main__":
    arg = sys.argv[1]
    target = Path(arg)

    if target.exists():
        is_folder = target.is_dir()
        file_stem = target.stem if is_folder else target.parent.stem
        
        if is_folder:
            print("Parsing multiple files")
            files = [f for f in target.iterdir() if f.is_file() and f.suffix == ACCEPTED_EXT]
            for f in files:
                generate_tokens_xml(f.parent, f)
                generate_parse_xml(f)
        elif ACCEPTED_EXT in target.name:
            generate_tokens_xml(target.parent, target)
            generate_parse_xml(target)
        else:
            raise ValueError(f"Target file must have {ACCEPTED_EXT} extenstion")
        
        print(f"Analysis completed")
    else:
        raise FileNotFoundError(f"{target} does not exist. Please check your target file or directory.")
