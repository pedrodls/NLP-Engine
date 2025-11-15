import re
from utils.text_utils import remove_accents

class Parser:
    @staticmethod
    def parse_predicate(predicate_str):
        """Converte string de predicado para (nome, argumentos)"""
        try:
            match = re.match(r'(\w+)\(([^)]+)\)', predicate_str)
            if match:
                name = match.group(1)
                args = [arg.strip() for arg in match.group(2).split(',')]
                name_normalized = remove_accents(name)
                return name_normalized, args
            return None, []
        except Exception as e:
            print(f"❌ Erro ao parsear predicado '{predicate_str}': {e}")
            return None, []
    
    @staticmethod
    def parse_rule(rule_str):
        """Converte string de regra para (conclusão, premissas)"""
        try:
            if ':-' not in rule_str:
                predicate = Parser.parse_predicate(rule_str.strip())
                return predicate, [] if predicate[0] else None
            
            conclusion_str, premises_str = rule_str.split(':-', 1)
            conclusion = Parser.parse_predicate(conclusion_str.strip())
            premises = [Parser.parse_predicate(p.strip()) for p in premises_str.split(',')]
            valid_premises = [p for p in premises if p[0] is not None]
            return conclusion, valid_premises
            
        except Exception as e:
            print(f"❌ Erro ao parsear regra '{rule_str}': {e}")
            return (None, []), []
    
    @staticmethod
    def predicate_to_string(predicate):
        """Converte predicado (nome, args) para string"""
        try:
            name, args = predicate
            return f"{name}({', '.join(args)})"
        except Exception as e:
            print(f"❌ Erro ao converter predicado para string: {e}")
            return "erro()"