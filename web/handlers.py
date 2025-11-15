import json
import os
from config.settings import Config
from utils.logger import Logger, log_kb_operation
from nlp.execute import process_text_and_update_kb
from inference.execute import execute_query
from .validators import Validators

class KnowledgeBaseHandler:
    """Handler para operações da base de conhecimento"""
    
    @staticmethod
    def load_knowledge_base():
        """Carrega base de conhecimento"""
        Logger.debug(f"Carregando base de: {Config.KNOWLEDGE_BASE_FILE}")
        Logger.debug(f"Arquivo existe: {os.path.exists(Config.KNOWLEDGE_BASE_FILE)}")
        
        if os.path.exists(Config.KNOWLEDGE_BASE_FILE):
            try:
                with open(Config.KNOWLEDGE_BASE_FILE, 'r', encoding='utf-8') as f:
                    kb = json.load(f)
                log_kb_operation("Base carregada", kb)
                return kb
            except Exception as e:
                Logger.error(f"Erro ao carregar base: {e}")
                return {"facts": [], "rules": []}
        else:
            Logger.warning("Arquivo não existe, retornando base vazia")
            return {"facts": [], "rules": []}
    
    @staticmethod
    def save_knowledge_base(kb):
        """Salva base de conhecimento"""
        Logger.debug(f"Salvando base em: {Config.KNOWLEDGE_BASE_FILE}")
        try:
            with open(Config.KNOWLEDGE_BASE_FILE, 'w', encoding='utf-8') as f:
                json.dump(kb, f, ensure_ascii=False, indent=2)
            
            log_kb_operation("Base salva", kb)
            KnowledgeBaseHandler._verify_save()
            
        except Exception as e:
            Logger.error(f"Erro ao salvar base: {e}")
    
    @staticmethod
    def _verify_save():
        """Verifica se o arquivo foi salvo corretamente"""
        try:
            with open(Config.KNOWLEDGE_BASE_FILE, 'r', encoding='utf-8') as f:
                saved_kb = json.load(f)
            Logger.success("Verificação de save bem-sucedida")
            log_kb_operation("Base verificada", saved_kb)
        except Exception as e:
            Logger.error(f"Erro ao verificar arquivo salvo: {e}")

class TextUploadHandler:
    """Handler para upload de texto"""
    
    @staticmethod
    def handle_upload(request):
        """Processa upload de texto"""
        # Validação do ficheiro
        file = request.files.get('text_file')
        is_valid, message = Validators.validate_file_upload(file)
        if not is_valid:
            return {'success': False, 'error': message}, 400
        
        try:
            # Processa o texto
            text_content = file.read().decode('utf-8')
            result = process_text_and_update_kb(text_content, Config.KNOWLEDGE_BASE_FILE)
            
            if result['success']:
                response_data = {
                    'success': True,
                    'message': f"Texto processado com sucesso! Extraídos {len(result['facts_extracted'])} fatos e {len(result['rules_extracted'])} regras.",
                    'new_facts': result['new_facts'],
                    'new_rules': result['new_rules'],
                    'total_facts': result['total_facts'],
                    'total_rules': result['total_rules']
                }
                Logger.success("Upload processado com sucesso")
                return response_data, 200
            else:
                Logger.error(f"Erro no processamento: {result['error']}")
                return {'success': False, 'error': result['error']}, 400
                
        except Exception as e:
            Logger.error(f"Erro ao processar ficheiro: {e}")
            return {'success': False, 'error': f'Erro ao processar ficheiro: {str(e)}'}, 500

class QueryHandler:
    """Handler para execução de consultas"""
    
    @staticmethod
    def handle_query(request):
        """Processa consulta lógica"""
        # Validação do request
        is_valid, result = Validators.validate_json_request(request)
        if not is_valid:
            return {'success': False, 'error': result}, 400
        
        data = result  # result contém os dados JSON
        query_str = data.get('query', '').strip()
        
        # Validação da consulta
        is_valid, message = Validators.validate_query_format(query_str)
        if not is_valid:
            return {'success': False, 'error': message}, 400
        
        try:
            # Executa a consulta
            result = execute_query(query_str, Config.KNOWLEDGE_BASE_FILE)
            result = QueryHandler._ensure_result_structure(result, query_str)
            
            Logger.success(f"Consulta executada: {query_str} -> {result['result']}")
            return result, 200
            
        except Exception as e:
            Logger.error(f"Erro na consulta: {e}")
            return {
                'success': False,
                'error': f'Erro ao executar consulta: {str(e)}'
            }, 500
    
    @staticmethod
    def _ensure_result_structure(result, query_str):
        """Garante estrutura correta do resultado"""
        if not isinstance(result, dict):
            return {
                'success': False,
                'query': query_str,
                'result': 'desconhecido',
                'error': 'Resposta do motor de inferência inválida'
            }
        
        # Define valores padrão
        result.setdefault('success', False)
        result.setdefault('query', query_str)
        result.setdefault('result', 'desconhecido')
        result.setdefault('proof_tree', {})
        result.setdefault('substitution', {})
        
        return result