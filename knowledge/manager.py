import json
import os

class KnowledgeManager:
    def __init__(self, kb_file):
        self.kb_file = kb_file
    
    def load_knowledge_base(self):
        """Carrega base de conhecimento"""
        try:
            with open(self.kb_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print("📊 Arquivo não encontrado, criando nova base")
            return {"facts": [], "rules": []}
        except json.JSONDecodeError as e:
            print(f"📊 Erro JSON, criando nova base: {e}")
            return {"facts": [], "rules": []}
    
    def save_knowledge_base(self, kb):
        """Salva base de conhecimento"""
        print(f"💾 Salvando: {len(kb['facts'])} fatos, {len(kb['rules'])} regras")
        
        os.makedirs(os.path.dirname(self.kb_file), exist_ok=True)
        
        with open(self.kb_file, 'w', encoding='utf-8') as f:
            json.dump(kb, f, ensure_ascii=False, indent=2)
        
        # Verificação
        self._verify_save()
    
    def _verify_save(self):
        """Verifica se o arquivo foi salvo corretamente"""
        try:
            with open(self.kb_file, 'r', encoding='utf-8') as f:
                saved_kb = json.load(f)
            print(f"✅ Base salva: {len(saved_kb['facts'])} fatos, {len(saved_kb['rules'])} regras")
            print(f"✅ Verificação: Arquivo existe? {os.path.exists(self.kb_file)}")
        except Exception as e:
            print(f"❌ Erro ao verificar arquivo salvo: {e}")
    
    def update_knowledge(self, kb, new_facts, new_rules):
        """Atualiza base com novos fatos e regras"""
        existing_facts = set(kb['facts'])
        existing_rules = set(kb['rules'])
        
        # Filtra duplicatas
        unique_facts = [f for f in new_facts if f not in existing_facts]
        unique_rules = [r for r in new_rules if r not in existing_rules]
        
        print(f"📥 Novos fatos: {len(unique_facts)}, Novas regras: {len(unique_rules)}")
        
        # Atualiza
        kb['facts'].extend(unique_facts)
        kb['rules'].extend(unique_rules)
        
        # Remove duplicatas
        kb['facts'] = list(set(kb['facts']))
        kb['rules'] = list(set(kb['rules']))
        
        return unique_facts, unique_rules