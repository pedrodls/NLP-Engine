class Prover:
    def __init__(self, facts, rules):
        self.facts = facts
        self.rules = rules
        self.max_depth = 5
    
    def prove(self, query_str, proof_tree=None, depth=0):
        """Tenta provar uma consulta"""
        if depth > self.max_depth:
            return "unknown", {"error": "Profundidade máxima excedida"}, {}
        
        from .parser import Parser
        
        if proof_tree is None:
            proof_tree = self._create_proof_node(query_str, "query", "pending")
        
        query_predicate = Parser.parse_predicate(query_str)
        if not query_predicate[0]:
            return "unknown", self._update_node(proof_tree, "error", error="Consulta mal formatada"), {}
        
        # Verifica fatos diretos
        result, proof_tree, substitution = self._check_facts(query_predicate, proof_tree)
        if result != "unknown":
            return result, proof_tree, substitution
        
        # Tenta provar com regras
        return self._check_rules(query_predicate, proof_tree, depth)
    
    def _create_proof_node(self, goal, node_type, status):
        """Cria nó da árvore de prova"""
        return {
            "goal": goal,
            "type": node_type,
            "status": status,
            "children": []
        }
    
    def _update_node(self, node, status, **kwargs):
        """Atualiza nó da árvore de prova"""
        node.update({"status": status, **kwargs})
        return node
    
    def _check_facts(self, query_predicate, proof_tree):
        """Verifica se a consulta é um fato direto"""
        from .parser import Parser
        
        query_name, query_args = query_predicate
        
        for fact_str in self.facts:
            fact_predicate = Parser.parse_predicate(fact_str)
            if not fact_predicate[0]:
                continue
                
            fact_name, fact_args = fact_predicate
            if query_name == fact_name and len(query_args) == len(fact_args):
                substitution = {}
                match = True
                
                for q_arg, f_arg in zip(query_args, fact_args):
                    if q_arg[0].isupper():
                        substitution[q_arg] = f_arg
                    elif q_arg != f_arg:
                        match = False
                        break
                
                if match:
                    return "true", self._update_node(
                        proof_tree, "proven", 
                        type="fact", fact=fact_str, substitution=substitution
                    ), substitution
        
        return "unknown", proof_tree, {}
    
    def _check_rules(self, query_predicate, proof_tree, depth):
        """Tenta provar usando regras"""
        from .parser import Parser
        from .unifier import Unifier
        
        query_name, query_args = query_predicate
        rule_applied = False
        
        for rule_str in self.rules:
            conclusion, premises = Parser.parse_rule(rule_str)
            if not conclusion[0] or not premises:
                continue
                
            concl_name, concl_args = conclusion
            if query_name == concl_name and len(query_args) == len(concl_args):
                rule_applied = True
                substitution = self._create_substitution(query_args, concl_args)
                
                if substitution is not None:
                    result, proof_tree = self._try_rule(
                        query_str=Parser.predicate_to_string(query_predicate),
                        rule_str=rule_str,
                        premises=premises,
                        substitution=substitution,
                        proof_tree=proof_tree,
                        depth=depth
                    )
                    if result == "true":
                        return result, proof_tree, substitution
        
        # Decisão final
        if rule_applied:
            return "false", self._update_node(
                proof_tree, "false", reason="Premissas não puderam ser provadas"
            ), {}
        else:
            return "unknown", self._update_node(
                proof_tree, "unknown", reason="Nenhum fato ou regra aplicável"
            ), {}
    
    def _create_substitution(self, query_args, rule_args):
        """Cria substituição entre argumentos"""
        substitution = {}
        for q_arg, r_arg in zip(query_args, rule_args):
            if r_arg[0].isupper():
                substitution[r_arg] = q_arg
            elif q_arg[0].isupper():
                substitution[q_arg] = r_arg
            elif q_arg != r_arg:
                return None
        return substitution
    
    def _try_rule(self, query_str, rule_str, premises, substitution, proof_tree, depth):
        """Tenta aplicar uma regra"""
        from .parser import Parser
        from .unifier import Unifier
        
        rule_node = self._create_proof_node(query_str, "rule", "pending")
        rule_node.update({"rule": rule_str, "substitution": substitution})
        
        all_proven = True
        premise_nodes = []
        
        for premise in premises:
            premise_substituted = Unifier.apply_substitution(premise, substitution)
            premise_str = Parser.predicate_to_string(premise_substituted)
            
            result, premise_tree, _ = self.prove(premise_str, None, depth + 1)
            premise_tree["premise"] = premise_str
            premise_tree["result"] = result
            premise_nodes.append(premise_tree)
            
            if result != "true":
                all_proven = False
        
        if all_proven:
            return "true", self._update_node(
                rule_node, "proven", children=premise_nodes
            )
        else:
            return "false", self._update_node(
                rule_node, "failed", children=premise_nodes
            )