"""Модуль лексического анализатора."""
import re

class Token:
    """Класс токена."""
    def __init__(self, type_: str, value: str):
        self.type = type_
        self.value = value

    def __repr__(self):
        return f"Token({self.type}, {self.value})"


class Lexer:
    """Разбивает текст на токены."""
    def __init__(self, text: str):
        self.text = text
        self.pos = 0
        self.tokens = []
        self.token_specs = [
            ('COMMENT', r'//.*'),
            ('HEX', r'0[xX][0-9a-fA-F]+'),
            ('NUM', r'\d+'),
            ('IS', r'\bis\b'),
            ('NAME', r'[a-zA-Z]+'),
            ('SKIP', r'[ \t\n\r]+'),
            ('LBRACKET', r'\['),
            ('RBRACKET', r'\]'),
            ('LPAREN', r'\('),
            ('RPAREN', r'\)'),
            ('LBRACE', r'\{'),
            ('RBRACE', r'\}'),
            ('QUOTE', r"'"),
            ('AT', r'@'),
            ('SEMI', r';'),
            ('ASSIGN', r'='),
            ('PLUS', r'\+'),
            ('MINUS', r'-'),
            ('MUL', r'\*'),
            ('COMMA', r','),
        ]
        self.regex = '|'.join(
            f'(?P<{name}>{pattern})' for name, pattern in self.token_specs
        )
        self.master_re = re.compile(self.regex)

    def tokenize(self) -> list:
        """Возвращает список токенов."""
        while self.pos < len(self.text):
            match = self.master_re.match(self.text, self.pos)
            if not match:
                raise SyntaxError(f"Неизвестный символ: {self.text[self.pos]}")
            
            kind = match.lastgroup
            value = match.group(kind)
            
            if kind == 'SKIP' or kind == 'COMMENT':
                pass
            elif kind == 'HEX':
                self.tokens.append(Token('NUM', str(int(value, 16))))
            elif kind == 'NUM':
                self.tokens.append(Token('NUM', value))
            else:
                self.tokens.append(Token(kind, value))
                
            self.pos = match.end()
        
        self.tokens.append(Token('EOF', ''))
        return self.tokens