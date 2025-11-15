import re

class Validators:
    """Validações para a aplicação web"""
    
    @staticmethod
    def validate_query_format(query_str):
        """Valida formato da consulta"""
        if not query_str:
            return False, "Consulta vazia"
        
        if not re.match(r'^\w+\([^)]+\)$', query_str):
            return False, "Formato inválido. Use: predicado(argumento) ex: mortal(socrates)"
        
        return True, "OK"
    
    @staticmethod
    def validate_file_upload(file):
        """Valida upload de ficheiro"""
        if not file:
            return False, "Nenhum ficheiro enviado"
        
        if file.filename == '':
            return False, "Nenhum ficheiro selecionado"
        
        if not file.filename.endswith('.txt'):
            return False, "Formato de ficheiro não suportado. Use .txt"
        
        return True, "OK"
    
    @staticmethod
    def validate_json_request(request):
        """Valida request JSON"""
        if not request.is_json:
            return False, "Content-Type deve ser application/json"
        
        data = request.get_json()
        if not data:
            return False, "Dados JSON inválidos ou vazios"
        
        return True, data