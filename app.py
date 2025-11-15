from flask import Flask
from config.settings import Config
from web.routes import setup_routes
from utils.logger import Logger

def create_app():
    """Factory function para criar a aplicação Flask"""
    app = Flask(__name__)
    
    # Configurações
    app.config['DEBUG'] = Config.DEBUG
    
    # Setup de rotas
    setup_routes(app)
    
    return app

if __name__ == '__main__':
    # Exibe configurações
    Config.print_config()
    
    # Cria e executa a aplicação
    app = create_app()
    
    Logger.success("🚀 Aplicação Flask iniciada!")
    app.run(host=Config.HOST, port=Config.PORT, debug=Config.DEBUG)