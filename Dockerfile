FROM python:3.11-slim-bookworm



WORKDIR /app

# Instalar dependências do sistema incluindo compiladores
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copiar requirements primeiro (cache eficiente)
COPY requirements.txt .

# Instalar dependências Python
RUN pip install --no-cache-dir -r requirements.txt

# Download do modelo do spaCy para português
RUN python -m spacy download pt_core_news_sm

# Copiar o código da aplicação
COPY . .

# Expor a porta
EXPOSE 5000

# Comando para executar a aplicação
CMD ["python", "app.py"]