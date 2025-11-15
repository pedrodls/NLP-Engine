from flask import render_template, jsonify, request  # ✅ Adicionar request aqui
from .handlers import KnowledgeBaseHandler, TextUploadHandler, QueryHandler
from utils.logger import Logger

def setup_routes(app):
    """Configura todas as rotas da aplicação"""
    
    @app.route('/')
    def index():
        """Página inicial"""
        Logger.debug("Acesso à página inicial")
        return render_template('index.html')
    
    @app.route('/knowledge-base')
    def knowledge_base():
        """Exibe a base de conhecimento atual"""
        Logger.debug("Acesso à base de conhecimento")
        kb = KnowledgeBaseHandler.load_knowledge_base()
        return render_template('knowledge_base.html', facts=kb['facts'], rules=kb['rules'])
    
    @app.route('/query')
    def query():
        """Página para fazer consultas"""
        Logger.debug("Acesso à página de consultas")
        return render_template('query.html')
    
    @app.route('/upload-text', methods=['POST'])
    def upload_text():
        """Processa upload de texto"""
        Logger.debug("Recebido pedido de upload de texto")
        result, status_code = TextUploadHandler.handle_upload(request)
        return jsonify(result), status_code
    
    @app.route('/execute-query', methods=['POST'])
    def execute_query_route():
        """Executa uma consulta lógica"""
        Logger.debug("Recebido pedido de execução de consulta")
        result, status_code = QueryHandler.handle_query(request)
        return jsonify(result), status_code
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        Logger.warning(f"Página não encontrada: {request.url}")
        return jsonify({'success': False, 'error': 'Página não encontrada'}), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        Logger.error(f"Erro interno: {error}")
        return jsonify({'success': False, 'error': 'Erro interno do servidor'}), 500