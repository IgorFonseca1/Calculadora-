import os

def limpar():
    os.system('cls' if os.name == 'nt' else 'clear')

def cabecalho():
    print("=" * 35)
    print("        CALCULADORA  v1.0")
    print("=" * 35)

def menu():
    print("\n  Operações:")
    print("  [1] Adição         (+)")
    print("  [2] Subtração      (-)")
    print("  [3] Multiplicação  (x)")
    print("  [4] Divisão        (/)")
    print("  [5] Potência       (^)")
    print("  [6] Resto          (%)")
    print("  [0] Sair")
    print("-" * 35)

def pegar_numero(mensagem):
    while True:
        try:
            return float(input(f"  {mensagem}: "))
        except ValueError:
            print("  !! Digite um número válido.")

def calcular(opcao, a, b):
    if opcao == '1':
        return a + b, "+"
    elif opcao == '2':
        return a - b, "-"
    elif opcao == '3':
        return a * b, "×"
    elif opcao == '4':
        if b == 0:
            return None, "/"
        return a / b, "/"
    elif opcao == '5':
        return a ** b, "^"
    elif opcao == '6':
        if b == 0:
            return None, "%"
        return a % b, "%"

def formatar(numero):
    if numero == int(numero):
        return str(int(numero))
    return f"{numero:.6f}".rstrip('0')

def main():
    historico = []

    while True:
        limpar()
        cabecalho()
        menu()

        opcao = input("  Escolha uma opção: ").strip()

        if opcao == '0':
            limpar()
            print("\n  Até mais!\n")
            break

        if opcao not in ['1','2','3','4','5','6']:
            input("  !! Opção inválida. Pressione Enter...")
            continue

        print()
        a = pegar_numero("Primeiro número")
        b = pegar_numero("Segundo número")

        resultado, simbolo = calcular(opcao, a, b)

        print("\n" + "=" * 35)
        if resultado is None:
            print("  !! Erro: divisão por zero!")
        else:
            expr = f"  {formatar(a)} {simbolo} {formatar(b)} = {formatar(resultado)}"
            print(expr)
            historico.append(expr.strip())

        if historico:
            print("\n  Histórico:")
            for item in historico[-5:]:
                print(f"    {item}")

        print("=" * 35)
        input("\n  Pressione Enter para continuar...")

if __name__ == "__main__":
    main()