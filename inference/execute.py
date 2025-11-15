import os
from inference.engine import InferenceEngine

def execute_query(query_str, kb_file=None):
    """Função simplificada para executar consultas via Flask"""
    if kb_file is None:
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        kb_file = os.path.join(BASE_DIR, 'knowledge_base.json')
    
    print(f"🚀 Executando consulta: {query_str}")
    
    engine = InferenceEngine(kb_file)
    
    if not engine.load_knowledge_base():
        return {"success": False, "error": "Base de conhecimento não carregada"}
    
    try:
        return engine.query(query_str)
    except Exception as e:
        print(f"❌ Erro: {e}")
        return {"success": False, "error": f"Erro interno: {str(e)}"}