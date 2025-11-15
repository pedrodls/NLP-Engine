import spacy
from .matchers import setup_matchers
from .extractors import extract_entities, extract_facts

class NLPProcessor:
    def __init__(self):
        self.nlp = None
        self.matcher = None
    
    def load_model(self):
        """Carrega o modelo spaCy"""
        try:
            self.nlp = spacy.load("pt_core_news_sm")
            self.matcher = setup_matchers(self.nlp)
            print("✅ Modelo spaCy carregado com sucesso!")
            return True
        except OSError:
            print("❌ Modelo spaCy não encontrado")
            return False
    
    def process_text(self, text):
        """Processa texto e extrai conhecimento"""
        if not self.nlp:
            return [], []
        
        print(f"📝 Processando texto: {text[:100]}...")
        doc = self.nlp(text)
        
        # Extrai entidades e fatos
        entities = extract_entities(doc)
        facts = extract_facts(doc, self.matcher, entities)
        
        return facts, entities