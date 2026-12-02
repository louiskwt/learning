from jack_tokenizer import JacKTokenizer
from ast_nodes import Keyword, TokenType
from pathlib import Path

ACCEPTED_EXT = ".jack"
XML_EXT = ".xml"
OPS = {"+", "-", "*", "/", "&", "|", "<", ">", "="}
UNARY_OPS = {"-", "~"}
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


class JackCompiler():
    def __init__(self, file: Path) -> None:
        output_file_path = file.parent / f"test_{file.stem}{XML_EXT}"
        self.output_file = open(output_file_path, "w")
        self.tokenizer = JacKTokenizer(file)
        self.tokenizer.advance()

    def set_file_name(self, filename: str) -> None:
        self.current_file_name = filename

    def current(self) -> str | None:
        return self.tokenizer.current_token

    def eat(self, n: int = 1, depth: int = 2) -> None:
        for _ in range(n):
            token_type = self.tokenizer.current_token_type
            value = self.tokenizer.current_token
            if not token_type or value is None:
                raise ValueError("Unexpected end of tokens")
            if token_type == TokenType.STRING_CONST.value:
                value = self.tokenizer.string_val()
            else:
                value = ESCAPE_SEQUENCES.get(value, value)
            white_space = " " * depth
            self.output_file.write(f"{white_space}<{token_type}> {value} </{token_type}>\n")
            self.tokenizer.advance()

    def compileClass(self, depth: int = 0) -> None:
        white_space = " " * depth
        self.output_file.write(f"{white_space}<class>\n")
        self.eat(3, depth=depth + 2)
        while self.current() in (Keyword.STATIC.value, Keyword.FIELD.value):
            self.compileClassVarDec(depth=depth + 2)

        while self.current() in (Keyword.CONSTRUCTOR.value, Keyword.FUNCTION.value, Keyword.METHOD.value):
            self.compileSubRoutine(depth=depth + 2)

        self.eat(depth=depth + 2)
        self.output_file.write(f"{white_space}</class>\n")
        self.output_file.close()

    def compileClassVarDec(self, depth: int = 2) -> None:
        white_space = " " * depth
        self.output_file.write(f"{white_space}<classVarDec>\n")
        while self.current() != ";":
            self.eat(depth=depth + 2)
        self.eat(depth=depth + 2)
        self.output_file.write(f"{white_space}</classVarDec>\n")

    def compileSubRoutine(self, depth: int = 2) -> None:
        white_space = " " * depth
        self.output_file.write(f"{white_space}<subroutineDec>\n")
        self.eat(n=4, depth=depth + 2)
        self.compileParameterList(depth=depth + 2)
        self.eat(depth=depth + 2)
        self.compileSubRoutineBody(depth=depth + 2)
        self.output_file.write(f"{white_space}</subroutineDec>\n")

    def compileParameterList(self, depth: int) -> None:
        white_space = " " * depth
        self.output_file.write(f"{white_space}<parameterList>\n")
        while self.current() != ")":
            self.eat(depth=depth + 2)
        self.output_file.write(f"{white_space}</parameterList>\n")

    def compileSubRoutineBody(self, depth: int) -> None:
        white_space = " " * depth
        self.output_file.write(f"{white_space}<subroutineBody>\n")
        self.eat(depth=depth + 2)
        while self.current() == Keyword.VAR.value:
            self.compileVarDec(depth=depth + 2)
        self.compileStatements(depth=depth + 2)
        self.eat(depth=depth + 2)
        self.output_file.write(f"{white_space}</subroutineBody>\n")

    def compileVarDec(self, depth: int) -> None:
        white_space = " " * depth
        self.output_file.write(f"{white_space}<varDec>\n")
        while self.current() != ";":
            self.eat(depth=depth + 2)
        self.eat(depth=depth + 2)
        self.output_file.write(f"{white_space}</varDec>\n")

    def compileStatements(self, depth: int) -> None:
        white_space = " " * depth
        self.output_file.write(f"{white_space}<statements>\n")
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
        self.output_file.write(f"{white_space}</statements>\n")

    def compileLet(self, depth: int) -> None:
        white_space = " " * depth
        self.output_file.write(f"{white_space}<letStatement>\n")
        self.eat(2, depth=depth + 2)
        if self.current() == "[":
            self.eat(depth=depth + 2)
            self.compileExpression(depth=depth + 2)
            self.eat(depth=depth + 2)
        self.eat(depth=depth + 2)
        self.compileExpression(depth=depth + 2)
        self.eat(depth=depth + 2)
        self.output_file.write(f"{white_space}</letStatement>\n")

    def compileIf(self, depth: int) -> None:
        white_space = " " * depth
        self.output_file.write(f"{white_space}<ifStatement>\n")
        self.eat(2, depth=depth + 2)
        self.compileExpression(depth=depth + 2)
        self.eat(2, depth=depth + 2)
        self.compileStatements(depth=depth + 2)
        self.eat(depth=depth + 2)
        if self.current() == Keyword.ELSE.value:
            self.eat(2, depth=depth + 2)
            self.compileStatements(depth=depth + 2)
            self.eat(depth=depth + 2)
        self.output_file.write(f"{white_space}</ifStatement>\n")

    def compileWhile(self, depth: int) -> None:
        white_space = " " * depth
        self.output_file.write(f"{white_space}<whileStatement>\n")
        self.eat(2, depth=depth + 2)
        self.compileExpression(depth=depth + 2)
        self.eat(2, depth=depth + 2)
        self.compileStatements(depth=depth + 2)
        self.eat(depth=depth + 2)
        self.output_file.write(f"{white_space}</whileStatement>\n")

    def compileDo(self, depth: int) -> None:
        white_space = " " * depth
        self.output_file.write(f"{white_space}<doStatement>\n")
        self.eat(2, depth=depth + 2)
        if self.current() == ".":
            self.eat(2, depth=depth + 2)
        self.eat(depth=depth + 2)
        self.compileExpressionList(depth=depth + 2)
        self.eat(2, depth=depth + 2)
        self.output_file.write(f"{white_space}</doStatement>\n")

    def compileReturn(self, depth: int) -> None:
        white_space = " " * depth
        self.output_file.write(f"{white_space}<returnStatement>\n")
        self.eat(depth=depth + 2)
        if self.current() != ";":
            self.compileExpression(depth=depth + 2)
        self.eat(depth=depth + 2)
        self.output_file.write(f"{white_space}</returnStatement>\n")

    def compileExpression(self, depth: int) -> None:
        white_space = " " * depth
        self.output_file.write(f"{white_space}<expression>\n")
        self.compileTerm(depth=depth + 2)
        while self.current() in OPS:
            self.eat(depth=depth + 2)
            self.compileTerm(depth=depth + 2)
        self.output_file.write(f"{white_space}</expression>\n")

    def compileTerm(self, depth: int) -> None:
        white_space = " " * depth
        self.output_file.write(f"{white_space}<term>\n")
        token = self.current()
        token_type = self.tokenizer.current_token_type
        child = depth + 2
        if token_type in (TokenType.INT_CONST.value, TokenType.STRING_CONST.value):
            self.eat(depth=child)
        elif token in KEYWORD_CONSTANTS:
            self.eat(depth=child)
        elif token == "(":
            self.eat(depth=child)
            self.compileExpression(depth=child)
            self.eat(depth=child)
        elif token in UNARY_OPS:
            self.eat(depth=child)
            self.compileTerm(depth=child)
        else:
            self.eat(depth=child)
            if self.current() == "[":
                self.eat(depth=child)
                self.compileExpression(depth=child)
                self.eat(depth=child)
            elif self.current() == "(":
                self.eat(depth=child)
                self.compileExpressionList(depth=child)
                self.eat(depth=child)
            elif self.current() == ".":
                self.eat(2, depth=child)
                self.eat(depth=child)
                self.compileExpressionList(depth=child)
                self.eat(depth=child)
        self.output_file.write(f"{white_space}</term>\n")

    def compileExpressionList(self, depth: int) -> None:
        white_space = " " * depth
        self.output_file.write(f"{white_space}<expressionList>\n")
        if self.current() != ")":
            self.compileExpression(depth=depth + 2)
            while self.current() == ",":
                self.eat(depth=depth + 2)
                self.compileExpression(depth=depth + 2)
        self.output_file.write(f"{white_space}</expressionList>\n")
