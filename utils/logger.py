import os
from config.settings import Config

class Logger:
    """Sistema de logging consistente"""
    
    @staticmethod
    def info(message):
        print(f"ℹ️  {message}")
    
    @staticmethod
    def success(message):
        print(f"✅ {message}")
    
    @staticmethod
    def error(message):
        print(f"❌ {message}")
    
    @staticmethod
    def warning(message):
        print(f"⚠️  {message}")
    
    @staticmethod
    def debug(message):
        if Config.DEBUG:
            print(f"🐛 {message}")

def log_kb_operation(operation, kb_data=None):
    """Log de operações na base de conhecimento"""
    if kb_data:
        facts_count = len(kb_data.get('facts', []))
        rules_count = len(kb_data.get('rules', []))
        Logger.info(f"{operation}: {facts_count} fatos, {rules_count} regras")
    else:
        Logger.info(operation)