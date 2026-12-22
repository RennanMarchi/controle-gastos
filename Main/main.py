import json
from pathlib import Path

ARQUIVO = Path("gastos.json")


def carregar_gastos():
    if ARQUIVO.exists():
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def salvar_gastos(gastos):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(gastos, f, ensure_ascii=False, indent=2)


def adicionar_gasto(gastos):
    descricao = input("Descrição: ").strip()
    if not descricao:
        print("A descrição não pode ficar vazia.")
        return

    try:
        valor = float(input("Valor: R$ ").replace(",", "."))
    except ValueError:
        print("Valor inválido. Use apenas números, por exemplo: 25.50")
        return

    if valor <= 0:
        print("O valor precisa ser maior que zero.")
        return

    categoria = input("Categoria: ").strip().title()
    if not categoria:
        categoria = "Outros"

    gastos.append({"descricao": descricao, "valor": valor, "categoria": categoria})
    salvar_gastos(gastos)
    print("Gasto adicionado!")


def listar_gastos(gastos):
    if not gastos:
        print("Nenhum gasto cadastrado.")
        return

    for numero, gasto in enumerate(gastos, start=1):
        print(f"{numero}. {gasto['descricao']} - {gasto['categoria']} - R$ {gasto['valor']:.2f}")


def total_gastos(gastos):
    if not gastos:
        print("Nenhum gasto cadastrado.")
        return

    total = sum(gasto["valor"] for gasto in gastos)
    print(f"Total gasto: R$ {total:.2f}")


def total_por_categoria(gastos):
    if not gastos:
        print("Nenhum gasto cadastrado.")
        return

    totais = {}
    for gasto in gastos:
        categoria = gasto["categoria"]
        totais[categoria] = totais.get(categoria, 0) + gasto["valor"]

    for categoria, total in totais.items():
        print(f"{categoria}: R$ {total:.2f}")


def remover_gasto(gastos):
    if not gastos:
        print("Nenhum gasto cadastrado.")
        return

    listar_gastos(gastos)

    try:
        numero = int(input("Número do gasto a remover: "))
    except ValueError:
        print("Digite um número válido.")
        return

    if 1 <= numero <= len(gastos):
        removido = gastos.pop(numero - 1)
        salvar_gastos(gastos)
        print(f"Removido: {removido['descricao']}")
    else:
        print("Esse número não existe na lista.")


def main():
    gastos = carregar_gastos()
    while True:
        print("\n1 - Adicionar gasto\n2 - Listar gastos\n3 - Ver total\n4 - Total por categoria\n5 - Remover gasto\n0 - Sair")
        opcao = input("Escolha: ")
        if opcao == "1":
            adicionar_gasto(gastos)
        elif opcao == "2":
            listar_gastos(gastos)
        elif opcao == "3":
            total_gastos(gastos)
        elif opcao == "4":
            total_por_categoria(gastos)
        elif opcao == "5":
            remover_gasto(gastos)
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
