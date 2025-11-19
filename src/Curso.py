from .Disciplina import Disciplina

class Curso:
    def __init__(self, codigo, nome):
        self.codigo = codigo
        self.nome = nome
        self.disciplinas = []

    def adicionar_exemplo_disciplina(self):
        disciplina_poo = Disciplina("004", "Programação Orientada a Objetos", 64)
        self.disciplinas.append(disciplina_poo)

    def adicionar_disciplina(self):
        codigo = input("Código da disciplina: ")
        nome = input("Nome da disciplina: ")
        horas = int(input("Carga horária: "))

        disciplina = Disciplina(codigo, nome, horas)
        self.disciplinas.append(disciplina)

        print("Disciplina adicionada:")
        disciplina.imprimir_informacoes()

    def remover_disciplina(self):
        codigo = input("Código da disciplina a remover: ")
        self.disciplinas = [d for d in self.disciplinas if d.codigo != codigo]

    def editar_disciplina(self):
        codigo = input("Código da disciplina a editar: ")
        for d in self.disciplinas:
            if d.codigo == codigo:
                d.nome = input("Novo nome: ") or d.nome
                d.quantidade_horas = int(input("Nova carga horária: "))
                print("Disciplina atualizada.")
                return
        print("Disciplina não encontrada.")

    def imprimir_disciplinas(self):
        if not self.disciplinas:
            print("Nenhuma disciplina cadastrada.")
            return

        print(f"=== Disciplinas do curso {self.nome} ===")
        for d in self.disciplinas:
            d.imprimir_informacoes()

    def informacoes_curso(self):
        print(f"Curso {self.nome} - Código {self.codigo}")
