#!/bin/bash
set -e

echo "======================================"
echo "Configurando o ambiente do projeto..."
echo "======================================"

# Cria o ambiente virtual
echo "Criando ambiente virtual..."
python -m venv venv

# Ativa o ambiente virtual (Windows + Git Bash)
echo "Ativando ambiente virtual..."
source venv/Scripts/activate

# Atualiza o pip
echo "Atualizando pip..."
python -m pip install --upgrade pip

# Instala as dependências
echo "Instalando dependências..."
pip install -r requirements.txt

echo ""
echo "======================================"
echo "Ambiente configurado com sucesso!"
echo "======================================"