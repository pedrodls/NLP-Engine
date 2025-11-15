from spacy.matcher import Matcher

def setup_matchers(nlp):
    """Configura padrões para extração de fatos"""
    matcher = Matcher(nlp.vocab)
    
    patterns = [
        # [ENTIDADE] é um/uma [CATEGORIA]
        [{"POS": "PROPN"}, {"LEMMA": "ser"}, {"POS": "DET"}, {"POS": "NOUN"}],
        # [ENTIDADE] é [CATEGORIA]
        [{"POS": "PROPN"}, {"LEMMA": "ser"}, {"POS": "NOUN"}],
        # [ENTIDADE] era um/uma [CATEGORIA]
        [{"POS": "PROPN"}, {"LEMMA": "ser"}, {"POS": "DET"}, {"POS": "NOUN"}],
    ]
    
    for i, pattern in enumerate(patterns):
        matcher.add(f"FATO_{i}", [pattern])
    
    return matcher