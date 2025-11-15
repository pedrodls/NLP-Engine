class Unifier:
    @staticmethod
    def unify_simple(query_predicate, fact_predicate):
        """Unificação simples para encadeamento para frente"""
        query_name, query_args = query_predicate
        fact_name, fact_args = fact_predicate
        
        if query_name != fact_name or len(query_args) != len(fact_args):
            return None
        
        substitution = {}
        for q_arg, f_arg in zip(query_args, fact_args):
            if q_arg[0].isupper():  # Variável
                substitution[q_arg] = f_arg
            elif q_arg != f_arg:    # Constante diferente
                return None
        return substitution
    
    @staticmethod
    def apply_substitution(predicate, substitution):
        """Aplica substituições a um predicado"""
        name, args = predicate
        new_args = [substitution.get(arg, arg) for arg in args]
        return (name, new_args)