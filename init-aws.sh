#!/bin/bash
echo "--- Atualizando Lambda process_order ---"

# Variáveis
REGION="us-east-1"
ACCOUNT_ID="000000000000"
LAMBDA_ROLE_ARN="arn:aws:iam::${ACCOUNT_ID}:role/lambda-execution-role"

# Recriar a função Lambda process_order
echo "Recriando Lambda process_order..."
cd /var/task/lambdas/process_order && zip -r /tmp/process_order.zip ./*

awslocal lambda update-function-code \
    --function-name process_order \
    --zip-file fileb:///tmp/process_order.zip

echo "--- Atualização concluída ---"
echo "Teste novamente com o novo payload incluindo o campo 'valor'"