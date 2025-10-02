import json
import boto3
import uuid
from datetime import datetime

dynamodb = boto3.resource('dynamodb')
sns = boto3.client('sns')
table = dynamodb.Table('pedidos')

def handler(event, context):
    print("Evento recebido:", json.dumps(event))
    
    try:
        # Parse do body - pode vir de diferentes formas dependendo do API Gateway
        if 'body' in event:
            if isinstance(event['body'], str):
                body = json.loads(event['body'])
            else:
                body = event['body']
        else:
            body = event
        
        # Verificar campos obrigatórios com nomes mais flexíveis
        produto = body.get('produto') or body.get('product') or body.get('nome_produto')
        quantidade = body.get('quantidade') or body.get('quantity') or body.get('qtd')
        valor = body.get('valor') or body.get('price') or body.get('preco') or body.get('value')
        email = body.get('email') or body.get('cliente_email') or body.get('customer_email')
        
        if not all([produto, quantidade, valor, email]):
            return {
                'statusCode': 400,
                'body': json.dumps({
                    'message': 'Campos obrigatórios faltando. Use: produto, quantidade, valor, email'
                })
            }
        
        # Gerar ID único para o pedido
        pedido_id = str(uuid.uuid4())
        
        # Criar item do pedido
        pedido = {
            'pedidoId': pedido_id,
            'produto': produto,
            'quantidade': int(quantidade),
            'valor': float(valor),
            'email': email,
            'status': 'CRIADO',
            'dataCriacao': datetime.now().isoformat()
        }
        
        # Salvar no DynamoDB
        table.put_item(Item=pedido)
        
        # Publicar no SNS
        sns_topic_arn = 'arn:aws:sns:us-east-1:000000000000:PedidosCriados'
        sns.publish(
            TopicArn=sns_topic_arn,
            Message=json.dumps(pedido),
            Subject='Novo Pedido Criado'
        )
        
        return {
            'statusCode': 200,
            'body': json.dumps({
                'message': 'Pedido criado com sucesso',
                'pedidoId': pedido_id,
                'pedido': pedido
            })
        }
        
    except Exception as e:
        print('Erro:', str(e))
        return {
            'statusCode': 500,
            'body': json.dumps({
                'message': 'Erro interno do servidor',
                'error': str(e)
            })
        }