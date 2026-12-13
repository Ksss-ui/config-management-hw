"""Точка входа в транслятор."""
import argparse
import json
import sys
from src.lexer import Lexer
from src.parser import Parser

def main():
    parser = argparse.ArgumentParser(description="Транслятор учебного языка в JSON")
    parser.add_argument("--file", required=True, help="Путь к входному файлу")
    args = parser.parse_args()

    try:
        with open(args.file, "r", encoding="utf-8") as f:
            text = f.read()
        
        lexer = Lexer(text)
        tokens = lexer.tokenize()
        
        parser = Parser(tokens)
        result = parser.parse()
        
        print(json.dumps(result, indent=4, ensure_ascii=False))
        
    except SyntaxError as e:
        print(f"Синтаксическая ошибка: {e}", file=sys.stderr)
        sys.exit(1)
    except FileNotFoundError:
        print(f"Ошибка: Файл {args.file} не найден", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()