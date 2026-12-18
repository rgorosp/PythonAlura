'''
Script de notificação de usuários baseado em status.
Prioritários recebem notificação primeiro, seguidos pelos ativados.
Usuários inativos não são notificados.
'''

lista = [
    "Nome: Ana", "Status: Prioritario",
    "Nome: João", "Status: Ativado",
    "Nome: Maria", "Status: Inativo"
]

usuarios = [
    {"nome": lista[i].removeprefix("Nome: "),
     "status": lista[i + 1].removeprefix("Status: ")}
    for i in range(0, len(lista), 2)
]

# Prioritarios recebem primeiro; os demais elegíveis também são notificados.
para_notificar = [
    usuario for usuario in usuarios
    if usuario["status"] in ("Prioritario", "Ativado")
]
para_notificar.sort(key=lambda usuario: usuario["status"] != "Prioritario")

notificados = {usuario["nome"] for usuario in para_notificar}

for usuario in para_notificar:
    print(f"Notificação enviada para {usuario['nome']}.")

for usuario in usuarios:
    if usuario["nome"] not in notificados:
        print(f"{usuario['nome']} não foi notificado (status: {usuario['status']}).")

