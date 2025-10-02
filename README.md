# 🛍️ E-commerce LocalStack - Guia de Testes com Postman

Este projeto simula um ambiente AWS completo para processamento de pedidos de e-commerce usando LocalStack.

## 📋 Arquitetura do Sistema

API Gateway → Lambda (process_order) → DynamoDB → SNS → Lambdas (handle_payment, send_notification)
text


## 🚀 Pré-requisitos

- Docker e Docker Compose
- Postman ou similar
- LocalStack (já incluído no projeto)

## ⚡ Inicialização Rápida

1. **Inicie os containers:**
   ```bash
   docker-compose up -d

Execute o script de setup:
bash

./setup.sh

    Guarde as informações geradas:

        Endpoint da API

        API Key (chave de acesso)

🔑 Configuração no Postman
1. Criar Nova Requisição

    Método: POST

    URL: http://localhost:4566/restapis/{API_ID}/prod/_user_request_/pedidos

2. Configurar Headers
Key	Value
Content-Type	application/json
X-API-Key	sua_api_key_gerada
3. Configurar Body (JSON)
json

{
  "produto": "Notebook Dell Inspiron",
  "quantidade": 1,
  "valor": 2999.99,
  "email": "cliente@exemplo.com"
}

🧪 Exemplos de Payload para Teste
✅ Caso de Sucesso
json

{
  "produto": "Smartphone Samsung Galaxy",
  "quantidade": 2,
  "valor": 899.50,
  "email": "joao.silva@email.com"
}