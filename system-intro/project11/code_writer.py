from pathlib import Path


class CodeWriter:
    """Emits Jack VM commands (one instruction per line)."""

    def __init__(self, output_file_path: Path) -> None:
        self.output_file = open(output_file_path, "w")
        # Official-style: one index shared by IF_TRUE/FALSE/END; separate while index.
        self._if_index = 0
        self._while_index = 0

    def reset_labels(self) -> None:
        """Reset at each new function (official compiler is per-subroutine)."""
        self._if_index = 0
        self._while_index = 0

    def next_if_labels(self) -> tuple[str, str, str]:
        """Allocate IF_TRUE/IF_FALSE/IF_END with the same index, then bump."""
        n = self._if_index
        self._if_index += 1
        return (f"IF_TRUE{n}", f"IF_FALSE{n}", f"IF_END{n}")

    def next_while_labels(self) -> tuple[str, str]:
        n = self._while_index
        self._while_index += 1
        return (f"WHILE_EXP{n}", f"WHILE_END{n}")

    def write_push(self, segment: str, index: int) -> None:
        self.output_file.write(f"push {segment} {index}\n")

    def write_pop(self, segment: str, index: int) -> None:
        self.output_file.write(f"pop {segment} {index}\n")

    def write_arithmetic(self, command: str) -> None:
        self.output_file.write(f"{command}\n")

    def write_label(self, label: str) -> None:
        self.output_file.write(f"label {label}\n")

    def write_goto(self, label: str) -> None:
        self.output_file.write(f"goto {label}\n")

    def write_if(self, label: str) -> None:
        self.output_file.write(f"if-goto {label}\n")

    def write_call(self, name: str, n_args: int) -> None:
        self.output_file.write(f"call {name} {n_args}\n")

    def write_function(self, name: str, n_locals: int) -> None:
        self.reset_labels()
        self.output_file.write(f"function {name} {n_locals}\n")

    def write_return(self) -> None:
        self.output_file.write("return\n")

    def close(self) -> None:
        self.output_file.close()
