import re
from utils.text_utils import remove_accents

RULE_PATTERNS = [
    # (padrão_regex, template_regra)
    (r'todo\s+(\w+)\s+e\s+(\w+)', "{1}(X) :- {0}(X)"),
    (r'toda\s+(\w+)\s+e\s+(\w+)', "{1}(X) :- {0}(X)"),
    (r'se\s+(\w+)\s+e\s+(\w+)\s+entao\s+(\w+)\s+e\s+(\w+)', "{3}({2}) :- {1}({0})"),
]

def extract_rules(text):
    """Extrai regras lógicas do texto"""
    rules = []
    sentences = text.split('.')  # Divisão simples por frases
    
    for sentence in sentences:
        sentence = sentence.strip()
        if sentence:
            rule = _parse_rule_sentence(sentence)
            if rule:
                rules.append(rule)
    
    print(f"✅ Regras extraídas: {len(rules)}")
    for rule in rules:
        print(f"   - {rule}")
    
    return rules

def _parse_rule_sentence(sentence):
    """Analisa uma sentença para extrair regras"""
    text = sentence.lower()
    normalized_text = remove_accents(text)
    
    print(f"📝 Processando regra: '{sentence}' -> '{normalized_text}'")
    
    for pattern, template in RULE_PATTERNS:
        match = re.search(pattern, normalized_text)
        if match:
            return template.format(*match.groups())
    
    return None