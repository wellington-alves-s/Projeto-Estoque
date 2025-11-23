import json
import os
from datetime import datetime
from .produto import Produto

# Caminhos dos arquivos JSON
CAMINHO_ESTOQUE = os.path.join("dados", "estoque.json")
CAMINHO_MOV = os.path.join("dados", "movimentacoes.json")


# Funções auxiliares para carregar e salvar JSON
def carregar(caminho):
    if not os.path.exists(caminho):
        return []
    with open(caminho, "r", encoding="utf-8") as arquivo:
        try:
            return json.load(arquivo)
        except:
            return []


def salvar(dados, caminho):
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, indent=4, ensure_ascii=False)


def registrar_movimentacao(tipo, codigo, quantidade):
    movs = carregar(CAMINHO_MOV)
    registro = {
        "data": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "tipo": tipo,           # Entrada, Saída, etc
        "codigo": codigo,
        "quantidade": quantidade
    }
    movs.append(registro)
    salvar(movs, CAMINHO_MOV)


def buscar_produto(codigo):
    estoque = carregar(CAMINHO_ESTOQUE)
    for produto in estoque:
        if produto["codigo"] == codigo:
            return produto, estoque
    return None, estoque


# Funções principais
def cadastrar_produto():
    codigo = input("Código do produto: ")
    nome = input("Nome do produto: ")
    quantidade = int(input("Quantidade inicial: "))
    localizacao = input("Localização (Ex: Prateleira A3): ")

    estoque = carregar(CAMINHO_ESTOQUE)
    novo = Produto(codigo, nome, quantidade, localizacao)
    estoque.append(novo.to_dict())
    salvar(estoque, CAMINHO_ESTOQUE)

    registrar_movimentacao("Entrada (Cadastro)", codigo, quantidade)
    print("\n✅ Produto cadastrado com sucesso!\n")


def adicionar_estoque():
    codigo = input("Informe o código do produto: ")
    produto, estoque = buscar_produto(codigo)

    if produto is None:
        print("\n❌ ERRO: Produto NÃO encontrado!\n")
        return

    qtd = int(input("Quantidade a adicionar: "))
    produto["quantidade"] += qtd
    salvar(estoque, CAMINHO_ESTOQUE)

    registrar_movimentacao("Entrada", codigo, qtd)
    print("\n✅ Estoque atualizado com sucesso!\n")


def remover_estoque():
    codigo = input("Informe o código do produto: ")
    produto, estoque = buscar_produto(codigo)

    if produto is None:
        print("\n❌ ERRO: Produto NÃO encontrado!\n")
        return

    qtd = int(input("Quantidade a remover: "))

    if produto["quantidade"] >= qtd:
        produto["quantidade"] -= qtd
        salvar(estoque, CAMINHO_ESTOQUE)
        registrar_movimentacao("Saída", codigo, qtd)
        print("\n✅ Estoque atualizado com sucesso!\n")
    else:
        print("\n⚠ Quantidade insuficiente no estoque.\n")


# Relatórios
def relatorio_estoque():
    estoque = carregar(CAMINHO_ESTOQUE)
    print("\n📦 RELATÓRIO DE ESTOQUE\n")

    if len(estoque) == 0:
        print("Nenhum produto cadastrado.\n")
        return

    for p in estoque:
        print(f"{p['codigo']} - {p['nome']} | {p['quantidade']} unidades | Local: {p.get('localizacao', 'N/A')}")
    print()


def relatorio_movimentacoes():
    movs = carregar(CAMINHO_MOV)
    print("\n🔄 HISTÓRICO DE MOVIMENTAÇÕES\n")

    if len(movs) == 0:
        print("Nenhuma movimentação registrada.\n")
        return

    for m in movs:
        print(f"{m['data']} | {m['tipo']} | Código: {m['codigo']} | Qtd: {m['quantidade']}")
    print()


def relatorio_baixo_estoque():
    estoque = carregar(CAMINHO_ESTOQUE)
    print("\n⚠ PRODUTOS COM BAIXO ESTOQUE\n")

    if len(estoque) == 0:
        print("Nenhum produto cadastrado.\n")
        return

    encontrou = False
    for p in estoque:
        if p["quantidade"] <= 5:
            print(f"{p['codigo']} - {p['nome']} | {p['quantidade']} unidades")
            encontrou = True

    if not encontrou:
        print("Nenhum produto com nível crítico de estoque.\n")
    print()

def excluir_produto():
    codigo = input("Informe o código do produto a excluir: ")
    produto, estoque = buscar_produto(codigo)

    if produto is None:
        print("\n❌ ERRO: Produto NÃO encontrado!\n")
        return

    print(f"\n⚠ Você está prestes a excluir o produto:")
    print(f"- Código: {produto['codigo']}")
    print(f"- Nome: {produto['nome']}")
    print(f"- Quantidade atual: {produto['quantidade']} unidades\n")

    confirmacao = input("Tem certeza? (S/N): ").strip().upper()

    if confirmacao == "S":
        estoque.remove(produto)
        salvar(estoque, CAMINHO_ESTOQUE)

        registrar_movimentacao("Exclusão de Produto", codigo, produto["quantidade"])
        print("\n🗑 Produto excluído com sucesso!\n")
    else:
        print("\nOperação cancelada.\n")
