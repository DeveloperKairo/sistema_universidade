from .Curso import Curso

class Campus:
  def __init__ (self, codigo, nome, endereco):
    self.codigo = codigo
    self.nome = nome
    self.endereco = endereco

    self.cursos = []

  def adicionar_curso(self):
    codigo_curso = int(input("Digite o codigo do curso: "))
    nome_curso = input("Digite o nome do curso: ")

    curso = Curso(codigo_curso, nome_curso)

    self.cursos.append(curso)

    curso.informacoes_curso()





  