import json
import boto3
import os

endpoint_url = os.environ.get("AWS_ENDPOINT_URL")
ses = boto3.client('ses', endpoint_url=endpoint_url)
SENDER_EMAIL = "noreply@ecommerce.com" # O SES no LocalStack não valida isso

def handler(event, context):
    message = json.loads(event['Records'][0]['Sns']['Message'])
    pedido_id = message['pedidoId']
    cliente_email = message['cliente_email']
    valor = message['valor']

    print(f"Enviando notificação por e-mail para {cliente_email} sobre o pedido {pedido_id}")

    try:
        # Verifica se o email já foi verificado (no LocalStack, podemos pular)
        # ses.verify_email_identity(EmailAddress=cliente_email)
        
        ses.send_email(
            Source=SENDER_EMAIL,
            Destination={'ToAddresses': [cliente_email]},
            Message={
                'Subject': {'Data': f'Confirmação do seu Pedido: {pedido_id}'},
                'Body': {
                    'Text': {'Data': f'Olá! Seu pedido de R${valor} foi recebido e está sendo processado.'}
                }
            }
        )
        print("E-mail enviado com sucesso!")
    except Exception as e:
        print(f"Erro ao enviar e-mail: {e}")

    return {'status': 'sucesso'}