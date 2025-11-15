import os
from nlp.processor import NLPProcessor
from rules.patterns import extract_rules
from knowledge.manager import KnowledgeManager

class TextProcessor:
    def __init__(self):
        self.nlp_processor = NLPProcessor()
    
    def load_model(self):
        """Carrega modelo NLP"""
        return self.nlp_processor.load_model()
    
    def extract_knowledge(self, text):
        """
        Extrai fatos e regras do texto natural
        Returns: tuple (facts, rules)
        """
        # Extrai fatos usando NLP
        facts, entities = self.nlp_processor.process_text(text)
        
        # Extrai regras usando padrões
        rules = extract_rules(text)
        
        return facts, rules

def process_text_and_update_kb(text, kb_file=None):
    """
    Processa texto e atualiza a base de conhecimento
    """
    if kb_file is None:
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        kb_file = os.path.join(BASE_DIR, 'knowledge_base.json')
    
    print(f"📁 Processando texto. Arquivo: {kb_file}")
    print(f"📂 Arquivo existe: {os.path.exists(kb_file)}")
    
    processor = TextProcessor()
    knowledge_manager = KnowledgeManager(kb_file)
    
    if not processor.load_model():
        return {
            'success': False,
            'error': 'Modelo spaCy não carregado'
        }
    
    try:
        # Extrai conhecimento
        facts, rules = processor.extract_knowledge(text)
        
        # Carrega e atualiza base
        kb = knowledge_manager.load_knowledge_base()
        new_facts, new_rules = knowledge_manager.update_knowledge(kb, facts, rules)
        
        # Salva
        knowledge_manager.save_knowledge_base(kb)
        
        return {
            'success': True,
            'facts_extracted': facts,
            'rules_extracted': rules,
            'new_facts': new_facts,
            'new_rules': new_rules,
            'total_facts': len(kb['facts']),
            'total_rules': len(kb['rules'])
        }
        
    except Exception as e:
        print(f"❌ Erro crítico: {e}")
        import traceback
        traceback.print_exc()
        return {
            'success': False,
            'error': f"Erro no processamento: {str(e)}"
        }