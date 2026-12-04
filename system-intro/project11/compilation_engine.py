from jack_tokenizer import JacKTokenizer
from ast_nodes import Keyword, TokenType
from pathlib import Path
from symbol_table import SymbolTable, Kind
from code_writer import CodeWriter

ACCEPTED_EXT = ".jack"
XML_EXT = ".xml"
VM_EXT = ".vm"
SUBROUTINE_TYPES = {
    Keyword.CONSTRUCTOR.value,
    Keyword.FUNCTION.value,
    Keyword.METHOD.value,
}
CLASS_VAR_DECS = {
    Keyword.STATIC.value,
    Keyword.FIELD.value,
}
OPS = {"+", "-", "*", "/", "&", "|", "<", ">", "="}
OPS_MAP = {
    "+": "add",
    "-": "sub",
    "*": "Math.multiply",
    "/": "Math.divide",
    "&": "and",
    "|": "or",
    "<": "lt",
    ">": "gt",
    "=": "eq",
}

UNARY_OPS = {"-", "~"}

UNARY_OPS_MAP = {
    "-": "neg",
    "~": "not",
}

KEYWORD_CONSTANTS = {
    Keyword.TRUE.value,
    Keyword.FALSE.value,
    Keyword.NULL.value,
    Keyword.THIS.value,
}
ESCAPE_SEQUENCES = {
    "<": "&" + "lt;",
    ">": "&" + "gt;",
    "&": "&" + "amp;",
}

SEGMENTS_MAP = {
    Kind.STATIC.value: "static",
    Kind.FIELD.value: "this",
    Kind.ARG.value: "argument",
    Kind.VAR.value: "local",
}


class JackCompiler():
    def __init__(self, file: Path, mode: str = "xml") -> None:
        if mode not in ("xml", "vm"):
            raise ValueError(f"mode must be 'xml' or 'vm', got {mode!r}")
        self.mode = mode
        self.tokenizer = JacKTokenizer(file)
        self.tokenizer.advance()
        self.class_symbol_table = SymbolTable()
        self.subroutine_symbol_table = SymbolTable()
        self.subroutine_type = None
        self.subroutine_name = None
        self.subroutine_args = 0

        if mode == "xml":
            xml_path = file.parent / f"test_{file.stem}{XML_EXT}"
            self.xml_file = open(xml_path, "w")
            self.vm = None
        else:
            self.xml_file = None
            self.vm = CodeWriter(file.parent / f"{file.stem}{VM_EXT}")

    def _xml(self, text: str) -> None:
        """Write XML only in analyzer mode; no-op when compiling to VM."""
        if self.xml_file is not None:
            self.xml_file.write(text)

    def current(self) -> str | None:
        return self.tokenizer.current_token

    def eat(self, n: int = 1, depth: int = 2) -> None:
        for _ in range(n):
            token_type = self.tokenizer.current_token_type
            value = self.tokenizer.current_token
            if not token_type or value is None:
                raise ValueError("Unexpected end of tokens")
            if self.mode == "xml":
                if token_type == TokenType.STRING_CONST.value:
                    value = self.tokenizer.string_val()
                else:
                    value = ESCAPE_SEQUENCES.get(value, value)
                white_space = " " * depth
                self._xml(f"{white_space}<{token_type}> {value} </{token_type}>\n")
            self.tokenizer.advance()

    def compileClass(self, depth: int = 0) -> None:
        white_space = " " * depth
        self._xml(f"{white_space}<class>\n")
        # class ClassName {
        self.eat(depth=depth + 2)  # 'class'
        self.class_name = self.current()
        self.eat(depth=depth + 2)  # ClassName
        self.eat(depth=depth + 2)  # '{'

        while self.current() in CLASS_VAR_DECS:
            self.compileClassVarDec(depth=depth + 2)

        while self.current() in SUBROUTINE_TYPES:
            self.compileSubRoutine(depth=depth + 2)

        self.eat(depth=depth + 2)
        self._xml(f"{white_space}</class>\n")
        if self.xml_file is not None:
            self.xml_file.close()
        if self.vm is not None:
            self.vm.close()

    def _write_symbol_info(self, name: str, table: SymbolTable, depth: int) -> None:
        """XML annotation so we can eyeball kind/type/index after define/lookup."""
        white_space = " " * depth
        kind = table.kind_of(name).value
        typ = table.type_of(name)
        index = table.index_of(name)
        self._xml(
            f"{white_space}<symInfo> name={name} kind={kind} type={typ} index={index} </symInfo>\n"
        )
    

    def _resolve_symbol_table(self, name: str) -> SymbolTable | None:
        if name in self.subroutine_symbol_table:
            return self.subroutine_symbol_table
        elif name in self.class_symbol_table:
            return self.class_symbol_table
        else:
            return None
    
    
    def _kind_to_segment(self, kind: Kind) -> str:
        if kind.value not in SEGMENTS_MAP:
            raise ValueError(f"Invalid kind: {kind.value}")
        return SEGMENTS_MAP.get(kind.value, None)

    def _vm_push_var(self, name: str) -> None:
        table = self._resolve_symbol_table(name)
        if table is None:
            raise ValueError(f"Variable {name} not found in symbol tables")
        segment = self._kind_to_segment(table.kind_of(name))
        self.vm.write_push(segment, table.index_of(name))

    def _vm_pop_var(self, name: str) -> None:
        table = self._resolve_symbol_table(name)
        if table is None:
            raise ValueError(f"Variable {name} not found in symbol tables")
        segment = self._kind_to_segment(table.kind_of(name))
        self.vm.write_pop(segment, table.index_of(name))
    
    def _vm_cal(self, name: str, sub: str | None, n_args: int) -> None:
        """
        Emit call only. Receiver (this / object) must already be on the stack
        via _push_call_receiver; n_args is n_exps + extra from that helper.
        name = identifier before '(' or before '.'
        sub  = name after '.', or None for bare call
        """
        table = self._resolve_symbol_table(name)
        if sub is None:
            self.vm.write_call(f"{self.class_name}.{name}", n_args)
        elif table is not None:
            self.vm.write_call(f"{table.type_of(name)}.{sub}", n_args)
        else:
            self.vm.write_call(f"{name}.{sub}", n_args)
    
    def _push_call_receiver(self, name: str, sub: str | None) -> int:
        """Rturns extra arg count (0 or 1)"""
        if sub is None:
            self.vm.write_push("pointer", 0)
            return 1
        table = self._resolve_symbol_table(name)
        if table is not None:
            self._vm_push_var(name)
            return 1
        return 0


    def _annotate_if_var(self, name: str, depth: int) -> None:
        table = self._resolve_symbol_table(name)
        if table is not None:
            self._write_symbol_info(name, table, depth)


    def compileClassVarDec(self, depth: int = 2) -> None:
        # Grammar: ('static' | 'field') type varName (',' varName)* ';'
        white_space = " " * depth
        self._xml(f"{white_space}<classVarDec>\n")
        child = depth + 2

        # 1) kind token → Kind enum, then eat (writes <keyword> …)
        kind_token = self.current()
        if kind_token == Keyword.STATIC.value:
            kind = Kind.STATIC
        elif kind_token == Keyword.FIELD.value:
            kind = Kind.FIELD
        else:
            raise ValueError(f"Invalid class variable declaration: {kind_token}")
        self.eat(depth=child)

        # 2) type (int | char | boolean | className) — do NOT define this
        var_type = self.current()
        self.eat(depth=child)

        # 3) first varName + any ", varName" repeats
        while True:
            name = self.current()
            self.class_symbol_table.define(name, var_type, kind)
            self.eat(depth=child)
            self._write_symbol_info(name, self.class_symbol_table, depth=child)

            if self.current() == ",":
                self.eat(depth=child)  # consume comma, loop for next name
            else:
                break

        # 4) terminating ';'
        self.eat(depth=child)
        self._xml(f"{white_space}</classVarDec>\n")

    def compileSubRoutine(self, depth: int = 2) -> None:
        self.subroutine_symbol_table.reset()
        child = depth + 2
        white_space = " " * depth
        self._xml(f"{white_space}<subroutineDec>\n")
        self.subroutine_type = self.current()
        if self.subroutine_type not in SUBROUTINE_TYPES:
            raise ValueError(f"Invalid subroutine type: {self.subroutine_type}")
        
        # Methods receive the object as hidden argument 0; define it before
        # real params so their indexes start at 1.
        if self.subroutine_type == Keyword.METHOD.value:
            self.subroutine_symbol_table.define("this", self.class_name, Kind.ARG)

        self.eat(depth=child)
        self.eat(depth=child)
        self.subroutine_name = self.current()
        self.eat(depth=child)
        self.eat(depth=child) # '('
        self.subroutine_args = 0
        self.compileParameterList(depth=child)
        self.eat(depth=child)
        self.compileSubRoutineBody(depth=child)
        self._xml(f"{white_space}</subroutineDec>\n")

    def compileParameterList(self, depth: int) -> None:
        white_space = " " * depth
        self._xml(f"{white_space}<parameterList>\n")
        child = depth + 2

        while self.current() != ")":
            arg_type = self.current()
            self.eat(depth=child)
            arg_name = self.current()
            self.eat(depth=child)
            self.subroutine_symbol_table.define(arg_name, arg_type, Kind.ARG)
            self._write_symbol_info(arg_name, self.subroutine_symbol_table, depth=child)
            if self.current() == ",":
                self.eat(depth=child)  # consume comma, loop for next name
            else:
                break

        self._xml(f"{white_space}</parameterList>\n")

    def compileSubRoutineBody(self, depth: int) -> None:
        white_space = " " * depth
        self._xml(f"{white_space}<subroutineBody>\n")
        self.eat(depth=depth + 2)
        while self.current() == Keyword.VAR.value:
            self.compileVarDec(depth=depth + 2)
        
        if self.vm is not None:
            n_locals = self.subroutine_symbol_table.var_count(Kind.VAR)
            self.vm.write_function(f"{self.class_name}.{self.subroutine_name}", n_locals)

            if self.subroutine_type == Keyword.METHOD.value:
                # Align `this` (pointer 0) with the object passed as argument 0
                self.vm.write_push("argument", 0)
                self.vm.write_pop("pointer", 0)
            elif self.subroutine_type == Keyword.CONSTRUCTOR.value:
                # Allocate object: one word per field, then set `this`
                n_fields = self.class_symbol_table.var_count(Kind.FIELD)
                self.vm.write_push("constant", n_fields)
                self.vm.write_call("Memory.alloc", 1)
                self.vm.write_pop("pointer", 0)

        self.compileStatements(depth=depth + 2)
        self.eat(depth=depth + 2)
        self._xml(f"{white_space}</subroutineBody>\n")

    def compileVarDec(self, depth: int) -> None:
        white_space = " " * depth
        self._xml(f"{white_space}<varDec>\n")
        child = depth + 2

        kind_token = self.current()
        if kind_token == Keyword.VAR.value:
            kind = Kind.VAR
        else:
            raise ValueError(f"Invalid variable declaration: {kind_token}")
        self.eat(depth=child)
    
        var_type = self.current()
        self.eat(depth=child)

        while True:
            name = self.current()
            self.subroutine_symbol_table.define(name, var_type, kind)
            self.eat(depth=child)
            self._write_symbol_info(name, self.subroutine_symbol_table, depth=child)

            if self.current() == ",":
                self.eat(depth=child)  # consume comma, loop for next name
            else:
                break

        # 4) terminating ';'
        self.eat(depth=child)
        self._xml(f"{white_space}</varDec>\n")

    def compileStatements(self, depth: int) -> None:
        white_space = " " * depth
        self._xml(f"{white_space}<statements>\n")
        while self.current() in (
            Keyword.LET.value,
            Keyword.IF.value,
            Keyword.WHILE.value,
            Keyword.DO.value,
            Keyword.RETURN.value,
        ):
            if self.current() == Keyword.LET.value:
                self.compileLet(depth=depth + 2)
            elif self.current() == Keyword.IF.value:
                self.compileIf(depth=depth + 2)
            elif self.current() == Keyword.WHILE.value:
                self.compileWhile(depth=depth + 2)
            elif self.current() == Keyword.DO.value:
                self.compileDo(depth=depth + 2)
            else:
                self.compileReturn(depth=depth + 2)
        self._xml(f"{white_space}</statements>\n")

    def compileLet(self, depth: int) -> None:
        white_space = " " * depth
        child = depth + 2

        self._xml(f"{white_space}<letStatement>\n")
        self.eat(depth=child)
        name = self.current()
        self._annotate_if_var(name, depth=child)
        
        self.eat(depth=child)
        
        is_array = self.current() == "["

        if is_array:
            self.eat(depth=child) # "["
            # Official order: index, then base, then add
            self.compileExpression(depth=child)
            self.eat(depth=child)
            if self.vm is not None:
                self._vm_push_var(name)
                self.vm.write_arithmetic("add")

        self.eat(depth=child)  # '='
        self.compileExpression(depth=child)

        if self.vm is not None:
            if is_array:
                self.vm.write_pop("temp", 0)
                self.vm.write_pop("pointer", 1)
                self.vm.write_push("temp", 0)
                self.vm.write_pop("that", 0)
            else:
                self._vm_pop_var(name)
    
        self.eat(depth=child)  # ';'
        self._xml(f"{white_space}</letStatement>\n")


    def compileIf(self, depth: int) -> None:
        # Official flowchart + shared index for TRUE/FALSE/END:
        #   cond; if-goto IF_TRUEn; goto IF_FALSEn
        # label IF_TRUEn; A; [goto IF_ENDn]
        # label IF_FALSEn; [B]
        # [label IF_ENDn]
        white_space = " " * depth
        child = depth + 2
        self._xml(f"{white_space}<ifStatement>\n")

        if_true = if_false = if_end = None
        if self.vm is not None:
            if_true, if_false, if_end = self.vm.next_if_labels()

        self.eat(depth=child)   # 'if'
        self.eat(depth=child)   # '('
        self.compileExpression(depth=child)
        self.eat(depth=child)   # ')'
        self.eat(depth=child)   # '{'

        if self.vm is not None:
            self.vm.write_if(if_true)
            self.vm.write_goto(if_false)
            self.vm.write_label(if_true)

        self.compileStatements(depth=child)
        self.eat(depth=child)   # '}'

        if self.current() == Keyword.ELSE.value:
            if self.vm is not None:
                self.vm.write_goto(if_end)
                self.vm.write_label(if_false)
            self.eat(depth=child)  # 'else'
            self.eat(depth=child)  # '{'
            self.compileStatements(depth=child)
            self.eat(depth=child)  # '}'
            if self.vm is not None:
                self.vm.write_label(if_end)
        else:
            if self.vm is not None:
                self.vm.write_label(if_false)

        self._xml(f"{white_space}</ifStatement>\n")

    def compileWhile(self, depth: int) -> None:
        # while (cond) { body }
        # label WHILE_EXPn
        #   cond; not; if-goto WHILE_ENDn
        #   body
        #   goto WHILE_EXPn
        # label WHILE_ENDn
        white_space = " " * depth
        child = depth + 2
        self._xml(f"{white_space}<whileStatement>\n")

        while_exp = while_end = None
        if self.vm is not None:
            while_exp, while_end = self.vm.next_while_labels()
            self.vm.write_label(while_exp)

        self.eat(depth=child)   # 'while'
        self.eat(depth=child)   # '('
        self.compileExpression(depth=child)
        self.eat(depth=child)   # ')'
        self.eat(depth=child)   # '{'

        if self.vm is not None:
            self.vm.write_arithmetic("not")
            self.vm.write_if(while_end)

        self.compileStatements(depth=child)
        self.eat(depth=child)   # '}'

        if self.vm is not None:
            self.vm.write_goto(while_exp)
            self.vm.write_label(while_end)

        self._xml(f"{white_space}</whileStatement>\n")

    def compileDo(self, depth: int) -> None:
        white_space = " " * depth
        child = depth + 2
        self._xml(f"{white_space}<doStatement>\n")
        self.eat(depth=child) # 'do'
        name = self.current()
        self.eat(depth=child)
        sub = None

        if self.current() == ".":
            self.eat(depth=child)
            sub = self.current()
            self.eat(depth=child)
        
        self.eat(depth=child) # "("
        extra_args = self._push_call_receiver(name, sub) if self.vm else 0
        n_exps = self.compileExpressionList(depth=child)
        self.eat(2, depth=child) # ");"

        if self.vm is not None:
            self._vm_cal(name, sub, n_exps + extra_args)
            self.vm.write_pop("temp", 0)

        self._xml(f"{white_space}</doStatement>\n")

    def compileReturn(self, depth: int) -> None:
        white_space = " " * depth
        self._xml(f"{white_space}<returnStatement>\n")
        self.eat(depth=depth + 2)
        if self.current() != ";":
            self.compileExpression(depth=depth + 2)
        elif self.vm is not None:
            self.vm.write_push("constant", 0)
        
        if self.vm is not None:
            self.vm.write_return()

        self.eat(depth=depth + 2)
        self._xml(f"{white_space}</returnStatement>\n")

    def compileExpression(self, depth: int) -> None:
        white_space = " " * depth
        child = depth + 2
        self._xml(f"{white_space}<expression>\n")
        self.compileTerm(depth=child)
        while self.current() in OPS:
            op_token = self.current()
            self.eat(depth=child)
            self.compileTerm(depth=child)
            if self.vm is not None:
                op = OPS_MAP.get(op_token, None)
                if op is not None:
                    if op in ("Math.multiply", "Math.divide"):
                        self.vm.write_call(op, 2)
                    else:
                        self.vm.write_arithmetic(op)
                else:
                    raise ValueError(f"Invalid operator: {op_token}")
        self._xml(f"{white_space}</expression>\n")

    def compileTerm(self, depth: int) -> None:
        white_space = " " * depth
        self._xml(f"{white_space}<term>\n")
        token = self.current()
        token_type = self.tokenizer.current_token_type
        child = depth + 2
        if token_type == TokenType.INT_CONST.value:
            if self.vm is not None and token_type == TokenType.INT_CONST.value:
                self.vm.write_push("constant", int(token))
            self.eat(depth=child)
        elif token_type == TokenType.STRING_CONST.value:
            string_val = self.tokenizer.string_val()
            if self.vm is not None:
                self.vm.write_push("constant", len(string_val))
                self.vm.write_call("String.new", 1)
                for char in string_val:
                    self.vm.write_push("constant", ord(char))
                    self.vm.write_call("String.appendChar", 2)
            self.eat(depth=child)
        elif token in KEYWORD_CONSTANTS:
            if self.vm is not None:
                if token in (Keyword.FALSE.value, Keyword.NULL.value, Keyword.TRUE.value):
                    self.vm.write_push("constant", 0)
                    if token == Keyword.TRUE.value:
                        self.vm.write_arithmetic("not")
                elif token == Keyword.THIS.value:
                    self.vm.write_push("pointer", 0)
                else:
                    raise ValueError(f"Invalid keyword constant: {token}")
            self.eat(depth=child)
        elif token == "(":
            self.eat(depth=child)
            self.compileExpression(depth=child)
            self.eat(depth=child)
        elif token in UNARY_OPS:
            self.eat(depth=child)
            self.compileTerm(depth=child)
            if self.vm is not None:
                self.vm.write_arithmetic(UNARY_OPS_MAP[token])
        else:
            # identifier: save name BEFORE eat — after eat, current is the next token
            name = token
            self.eat(depth=child)
            n_exps = 0

            if self.current() == "[":
                # varName [ expression ] — array variable use
                self.eat(depth=child) # "["
                
                self._annotate_if_var(name, depth=child)
                # Official order: index, then base, then add
                self.compileExpression(depth=child)

                if self.vm is not None:
                    self._vm_push_var(name)
                    self.vm.write_arithmetic("add")
                    self.vm.write_pop("pointer", 1)
                    self.vm.write_push("that", 0)

                self.eat(depth=child)
            elif self.current() == "(":
                # subroutineName ( expressionList ) — name is a function, not a var
                self.eat(depth=child)
                extra_args = self._push_call_receiver(name, None) if self.vm else 0
                n_exps = self.compileExpressionList(depth=child)
                if self.vm is not None:
                    self._vm_cal(name, None, n_exps + extra_args)
                self.eat(depth=child)
            elif self.current() == ".":
                # Class.fn(...) or var.fn(...) — annotate only if name is a var (object)
                self.eat(depth=child) # '.'
                sub = self.current()
             
                self.eat(depth=child)
                self.eat(depth=child)      # '('
                extra_args = self._push_call_receiver(name, sub) if self.vm else 0
                n_exps = self.compileExpressionList(depth=child)
                if self.vm is not None:
                    self._vm_cal(name, sub, n_exps + extra_args)
                self.eat(depth=child)      # ')'
            else:
                # plain varName
                self._annotate_if_var(name, depth=child)
                if self.vm is not None:
                    self._vm_push_var(name)

        self._xml(f"{white_space}</term>\n")

    def compileExpressionList(self, depth: int) ->  int:
        white_space = " " * depth
        child = depth + 2
        self._xml(f"{white_space}<expressionList>\n")
        n_expressions = 0
        if self.current() != ")":
            self.compileExpression(depth=child)
            n_expressions += 1
            while self.current() == ",":
                self.eat(depth=depth + 2)
                self.compileExpression(depth=depth + 2)
                n_expressions += 1
        self._xml(f"{white_space}</expressionList>\n")
        return n_expressions
