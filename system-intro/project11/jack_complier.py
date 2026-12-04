#!/usr/bin/env python
"""Jack → VM compiler driver. For XML / symbol debugging, use jack_analyzer.py."""
import sys
from pathlib import Path
from compilation_engine import ACCEPTED_EXT, JackCompiler


def compile_file(file: Path) -> None:
    # mode="vm": no XML; engine opens ClassName.vm and walks the same parse methods
    JackCompiler(file, mode="vm").compileClass()


def compile_target(target: Path) -> None:
    if target.is_dir():
        files = [f for f in target.iterdir() if f.is_file() and f.suffix == ACCEPTED_EXT]
        if not files:
            raise FileNotFoundError(f"No {ACCEPTED_EXT} files in {target}")
        print(f"Compiling {len(files)} file(s)")
        for f in files:
            compile_file(f)
    elif target.suffix == ACCEPTED_EXT:
        compile_file(target)
    else:
        raise ValueError(f"Target must be a {ACCEPTED_EXT} file or a directory")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: jack_complier.py <file_name | file_dir>")
        sys.exit(1)

    target = Path(sys.argv[1])
    if not target.exists():
        raise FileNotFoundError(f"{target} does not exist.")

    compile_target(target)
    print("Compilation completed")
