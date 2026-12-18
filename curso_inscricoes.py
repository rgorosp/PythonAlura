'''
Programa de inscrição em cursos.
Cada aluno pode se inscrever em um curso, respeitando o limite de vagas disponíveis.
'''

cursos = {
    "Python Avançado": {"vagas": 2, "inscritos": []},
    "Java para Iniciantes": {"vagas": 1, "inscritos": []},
    "Machine Learning": {"vagas": 0, "inscritos": []},
}
 
alunos = [
    {"nome": "Alice", "curso": "Python Avançado"},
    {"nome": "Bruno", "curso": "Python Avançado"},
    {"nome": "Carlos", "curso": "Java para Iniciantes"},
    {"nome": "Daniela", "curso": "Machine Learning"},
    {"nome": "Alice", "curso": "Python Avançado"},  # Tentativa de inscrição duplicada
]

def processando_inscricao(mensagem):
    print(mensagem)

for aluno in alunos:
    nome = aluno["nome"]
    curso = aluno["curso"]
    processando_inscricao(f'Inscrição de {nome} no curso {curso} em processamento..........')
    if curso not in cursos:
        print(f"Curso {curso} não encontrado.")
    elif nome in cursos[curso]["inscritos"]:
        print(f"{nome} já está inscrito no curso {curso}.")
    elif cursos[curso]["vagas"] <= 0:
        print(f"Curso {curso} sem vagas disponíveis.")
    else:
        cursos[curso]["inscritos"].append(nome)
        cursos[curso]["vagas"] -= 1
        print(f"{nome} inscrito com sucesso no curso {curso}.")
    print()  # Linha em branco para separar o processamento de cada inscrição

print("Resumo das inscrições:")
for curso, info in cursos.items():
    print(f"{curso}: {len(info['inscritos'])} inscritos, {info['vagas']} vagas restantes")

