import os

class Config:
    """Configurações da aplicação"""
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    KNOWLEDGE_BASE_FILE = os.path.join(BASE_DIR, 'knowledge_base.json')
    DEBUG = True
    HOST = '0.0.0.0'
    PORT = 5000
    
    @classmethod
    def print_config(cls):
        """Exibe configurações"""
        print("⚙️  Configurações da Aplicação:")
        print(f"   📁 Diretório base: {cls.BASE_DIR}")
        print(f"   📄 Arquivo da base: {cls.KNOWLEDGE_BASE_FILE}")
        print(f"   🐛 Debug: {cls.DEBUG}")
        print(f"   🌐 Host: {cls.HOST}:{cls.PORT}")