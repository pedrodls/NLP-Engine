import json
from .parser import Parser
from .unifier import Unifier
from .prover import Prover

class InferenceEngine:
    def __init__(self, kb_file='knowledge_base.json'):
        self.kb_file = kb_file
        self.facts = []
        self.rules = []
        self.inferred_facts = []
    
    def load_knowledge_base(self):
        """Carrega base de conhecimento"""
        try:
            with open(self.kb_file, 'r', encoding='utf-8') as f:
                kb = json.load(f)
            self.facts = kb.get('facts', [])
            self.rules = kb.get('rules', [])
            self.inferred_facts = []
            print(f"✅ Base carregada: {len(self.facts)} fatos, {len(self.rules)} regras")
            return True
        except FileNotFoundError:
            print(f"❌ Arquivo {self.kb_file} não encontrado")
            return False
        except Exception as e:
            print(f"❌ Erro ao carregar base: {e}")
            return False
    
    def forward_chain(self):
        """Encadeamento para frente"""
        print("🔄 Executando encadeamento para frente...")
        
        all_facts = set(self.facts)
        new_facts = set()
        changed = True
        iteration = 0
        
        while changed and iteration < 10:
            changed = False
            iteration += 1
            current_facts = all_facts.copy()
            
            for rule_str in self.rules:
                conclusion, premises = Parser.parse_rule(rule_str)
                if not conclusion[0] or len(premises) != 1:
                    continue
                
                new_facts_from_rule = self._apply_rule(conclusion, premises[0], current_facts)
                for new_fact_str in new_facts_from_rule:
                    if new_fact_str not in all_facts:
                        all_facts.add(new_fact_str)
                        new_facts.add(new_fact_str)
                        changed = True
                        print(f"  🎯 NOVO FATO: {new_fact_str}")
        
        new_facts_list = list(new_facts)
        self.inferred_facts.extend(new_facts_list)
        self.facts.extend(new_facts_list)
        self.facts = list(set(self.facts))
        
        print(f"✅ Encadeamento completo. {len(new_facts_list)} novos fatos.")
        return new_facts_list
    
    def _apply_rule(self, conclusion, premise, facts):
        """Aplica uma regra aos fatos"""
        new_facts = []
        premise_name, premise_args = premise
        
        for fact_str in facts:
            fact_predicate = Parser.parse_predicate(fact_str)
            if not fact_predicate[0]:
                continue
                
            fact_name, fact_args = fact_predicate
            if premise_name == fact_name and len(premise_args) == len(fact_args):
                substitution = Unifier.unify_simple(premise, fact_predicate)
                if substitution:
                    new_conclusion = Unifier.apply_substitution(conclusion, substitution)
                    new_facts.append(Parser.predicate_to_string(new_conclusion))
        
        return new_facts
    
    def query(self, query_str):
        """Executa uma consulta"""
        print(f"🎯 Consulta: {query_str}")
        
        self.forward_chain()
        prover = Prover(self.facts + self.inferred_facts, self.rules)
        result, proof_tree, substitution = prover.prove(query_str)
        
        result_text = {
            "true": "verdadeiro",
            "false": "falso", 
            "unknown": "desconhecido"
        }.get(result, "desconhecido")
        
        return {
            "success": result == "true",
            "query": query_str,
            "result": result_text,
            "result_type": result,
            "proof_tree": proof_tree,
            "substitution": substitution
        }