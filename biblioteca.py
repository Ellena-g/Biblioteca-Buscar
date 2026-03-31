# ============================================================
# Projeto: Sistema de busca de livros por número de identificação
# Disciplina: Algoritmos e Estruturas de Dados
# Estrutura utilizada: Tabela Hash (Dictionary)
# Linguagem: Python
# ============================================================


class Livro:
    """
    Classe responsável por representar um livro.
    Cada livro possui:
    - título
    - autor
    - número de identificação único (ID)
    """

    def __init__(self, titulo, autor, id):
        self.titulo = titulo
        self.autor = autor
        self.id = id


class Biblioteca:
    """
    Classe responsável por armazenar e gerenciar os livros.

    Utiliza uma tabela hash (dictionary) onde:

    chave = ID do livro
    valor = objeto Livro

    Complexidade:
    Inserção -> O(1)
    Busca -> O(1)
    """

    def __init__(self):
        # Estrutura hash para armazenamento dos livros
        self.livros = {}

    def adicionar_livro(self, livro):
        """
        Adiciona um livro na biblioteca.

        Parâmetro:
        livro -> objeto da classe Livro
        """

        self.livros[livro.id] = livro

    def buscar_livro_por_id(self, id):
        """
        Busca um livro pelo número de identificação.

        Retorna:
        objeto Livro caso exista
        None caso não exista
        """

        return self.livros.get(id)


# ================================
# Programa principal
# ================================

if __name__ == "__main__":

    # Criando biblioteca
    biblioteca = Biblioteca()

    # Criando livros
    livro1 = Livro("Tudo que deixamos inacabado", "Rebecca Yarros", 1)
    livro2 = Livro("Casas Estranhas", "Uketsu", 2)

    # Adicionando livros
    biblioteca.adicionar_livro(livro1)
    biblioteca.adicionar_livro(livro2)

    # Buscando livro pelo ID
    resultado = biblioteca.buscar_livro_por_id(2)

    # Exibindo resultado
    if resultado:
        print("Livro encontrado:")
        print("Título:", resultado.titulo)
        print("Autor:", resultado.autor)

    else:
        print("Este livro não foi encontrado.")
