class Produto:
    def __init__(self, codigo, nome, quantidade, localizacao):
        self.codigo = codigo
        self.nome = nome
        self.quantidade = quantidade
        self.localizacao = localizacao

    def to_dict(self):
        return {
            "codigo": self.codigo,
            "nome": self.nome,
            "quantidade": self.quantidade,
            "localizacao": self.localizacao
        }
