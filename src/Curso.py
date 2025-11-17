from .Disciplina import Disciplina

class Curso:
  def __init__ (self, codigo, nome):
    self.codigo = codigo
    self.nome = nome

    self.disciplinas = []

  def alterar_codigo(self):
    print(f"Código atual: {self.codigo}")

    self.codigo = int(input("Digite o novo código: "))

    print(f"Codigo atualizado: {self.codigo}")

  def alterar_nome(self):
    print(f"Nome atual: {self.nome}")

    self.nome = input("Digite o novo nome: ")

    print(f"Nome atualizado: {self.nome}")


  def adicionar_disciplina(self):
    codigo_disciplina = int(input("Digite o codigo da disciplina: "))
    nome_disciplina = input("Digite o nome da disciplina: ")
    horas = int("Digite a quantidade de horas da disciplina: ")

    disciplina = Disciplina(codigo_disciplina, nome_disciplina, horas)

    disciplina.imprimir_informacoes()

  def remover_disciplina(self):
    codigo_disciplina = int(input("Digite o código da disciplina: "))

    self.disciplinas = [c for c in self.disciplinas if c.numero != codigo_disciplina]

  def imprimir_disciplinas(self):
    print(f"=== Disciplinas de {self.nome} ===")
    for d in self.disciplinas:
      d.imprimir_informacoes()

  def informacoes_curso(self):
    print(f"""{self.nome} --- {self.codigo}""")
      
