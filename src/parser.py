"""Модуль парсера и транслятора в JSON."""
import json
from src.lexer import Token

class Parser:
    """Парсит токены и генерирует JSON."""
    def __init__(self, tokens: list):
        self.tokens = tokens
        self.pos = 0
        self.constants = {}

    def current_token(self) -> Token:
        return self.tokens[self.pos]

    def consume(self, expected_type: str) -> Token:
        token = self.current_token()
        if token.type != expected_type:
            raise SyntaxError(f"Ожидался {expected_type}, получен {token.type} ('{token.value}')")
        self.pos += 1
        return token

    def parse(self) -> dict:
        """Начинает парсинг."""
        result = {}
        while self.current_token().type != 'EOF':
            if self.current_token().type == 'NAME' and self.tokens[self.pos+1].type == 'IS':
                name = self.consume('NAME').value
                self.consume('IS')
                value = self.parse_value()
                self.consume('SEMI')
                self.constants[name] = value
                result[name] = value
            else:
                raise SyntaxError(f"Ожидалось объявление константы, получено {self.current_token().type}")
        return result

    def parse_value(self) -> object:
        """Парсит значение (число, массив, словарь или выражение)."""
        token = self.current_token()
        if token.type == 'NUM':
            self.pos += 1
            return int(token.value)
        elif token.type == 'NAME':
            self.pos += 1
            if token.value not in self.constants:
                raise SyntaxError(f"Неизвестная константа: {token.value}")
            return self.constants[token.value]
        elif token.type == 'QUOTE':
            return self.parse_array()
        elif token.type == 'AT':
            return self.parse_dict()
        elif token.type == 'LBRACKET':
            return self.parse_expression()
        else:
            raise SyntaxError(f"Ожидалось значение, получено {token.type}")

    def parse_array(self) -> list:
        """Парсит массив '(...)'."""
        self.consume('QUOTE')
        self.consume('LPAREN')
        arr = []
        while self.current_token().type != 'RPAREN':
            arr.append(self.parse_value())
        self.consume('RPAREN')
        return arr

    def parse_dict(self) -> dict:
        """Парсит словарь '@{'."""
        self.consume('AT')
        self.consume('LBRACE')
        d = {}
        while self.current_token().type != 'RBRACE':
            key = self.consume('NAME').value
            self.consume('ASSIGN')
            val = self.parse_value()
            self.consume('SEMI')
            d[key] = val
        self.consume('RBRACE')
        return d

    def parse_expression(self) -> int:
        """Парсит константное выражение (префиксная форма)."""
        self.consume('LBRACKET')
        op = self.current_token()
        
        if op.type in ('PLUS', 'MINUS', 'MUL'):
            self.pos += 1
            left = self.parse_value()
            right = self.parse_value()
            self.consume('RBRACKET')
            if op.type == 'PLUS': return left + right
            if op.type == 'MINUS': return left - right
            if op.type == 'MUL': return left * right
            
        elif op.type == 'NAME':
            self.pos += 1
            if op.value == 'mod':
                left = self.parse_value()
                right = self.parse_value()
                self.consume('RBRACKET')
                return left % right
            elif op.value == 'len':
                val = self.parse_value()
                self.consume('RBRACKET')
                return len(val)
            else:
                raise SyntaxError(f"Неизвестная функция: {op.value}")
        else:
            raise SyntaxError("Неверное выражение")