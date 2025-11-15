import re

def remove_accents(text):
    """Remove acentos do texto"""
    char_map = {
        'á': 'a', 'à': 'a', 'â': 'a', 'ã': 'a', 'ä': 'a',
        'é': 'e', 'è': 'e', 'ê': 'e', 'ë': 'e',
        'í': 'i', 'ì': 'i', 'î': 'i', 'ï': 'i',
        'ó': 'o', 'ò': 'o', 'ô': 'o', 'õ': 'o', 'ö': 'o',
        'ú': 'u', 'ù': 'u', 'û': 'u', 'ü': 'u',
        'ç': 'c', 'ñ': 'n'
    }
    
    return ''.join(char_map.get(char, char) for char in text)

def normalize_entity(text):
    """Normaliza texto da entidade (mantém acentos nos nomes)"""
    try:
        text = text.lower().strip()
        # Remove caracteres especiais, mantendo letras acentuadas
        text = re.sub(r'[^a-zA-Z0-9áàâãéèêíìîóòôõúùûçñ]', '', text)
        print(f"🔤 Normalização: '{text}'")
        return text
    except Exception as e:
        print(f"❌ Erro na normalização: {e}")
        return text.lower()