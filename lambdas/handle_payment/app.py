import json
import boto3
import os

endpoint_url = os.environ.get("AWS_ENDPOINT_URL")
dynamodb = boto3.resource('dynamodb', endpoint_url=endpoint_url)

def handler(event, context):
    table_name = os.environ['DYNAMODB_TABLE']
    table = dynamodb.Table(table_name)
    
    # O evento do SNS contém uma lista de Records
    message = json.loads(event['Records'][0]['Sns']['Message'])
    pedido_id = message['pedidoId']
    
    print(f"Processando pagamento para o pedido: {pedido_id}")
    
    # --- LÓGICA DE PAGAMENTO SIMULADA ---
    # Aqui você integraria com um gateway de pagamento (Stripe, etc.)
    # Para o protótipo, vamos apenas simular sucesso.
    pagamento_sucesso = True
    
    if pagamento_sucesso:
        print(f"Pagamento para {pedido_id} aprovado.")
        table.update_item(
            Key={'pedidoId': pedido_id},
            UpdateExpression='SET #status_pedido = :val',
            ExpressionAttributeNames={'#status_pedido': 'status'},
            ExpressionAttributeValues={':val': 'PAGO'}
        )
    else:
        print(f"Pagamento para {pedido_id} falhou.")
        # Lógica para tratar falha no pagamento
    
    return {'status': 'sucesso'}