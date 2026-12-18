'''
Script de processamento de pedidos de uma loja.
Verifica se o pagamento foi aprovado e se o estoque está disponível.
Pedidos com pagamento aprovado e estoque disponível são processados com sucesso.
'''

pedidos = [
    {"id": 101, "pagamento_aprovado": True, "estoque_disponivel": True},
    {"id": 102, "pagamento_aprovado": True, "estoque_disponivel": False},
    {"id": 103, "pagamento_aprovado": False, "estoque_disponivel": True},
    {"id": 104, "pagamento_aprovado": True, "estoque_disponivel": True},
    {"id": 105, "pagamento_aprovado": False, "estoque_disponivel": False},
]

def processando_pedido(mensagem):
    print(mensagem)

# Processamento dos pedidos
for pedido in pedidos:
    processando_pedido(f'Pedido {pedido["id"]} em processamento..........')
    if not pedido["pagamento_aprovado"]:
        print(f"Pedido {pedido['id']} não aprovado no pagamento.")
    elif not pedido["estoque_disponivel"]:
        print(f"Pedido {pedido['id']} sem estoque disponível.")
    else:
        print(f"Pedido {pedido['id']} processado com sucesso.")
    print()  # Linha em branco para separar o processamento de cada pedido
