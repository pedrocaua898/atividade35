# O usuário informa sua categoria de cliente (bronze, prata, ouro, diamante) e o valor da compra.

# Bronze: sem desconto

# Prata: 5%

# Ouro: 10%

# Diamante: 15%
# Calcule e mostre o valor final com desconto.


nome = str(input("Digite seu nome : "))
compra = float(input(" digite o valor da sua compra : "))
categorias = str(input("Digite sua categoria de cliente : "))

if categorias == "bronze":
    print(f"O valor da sua compra é {compra}")

elif categorias == "prata":
    total_prata = compra - (compra * 0.05)
    print(f"O valor da sua compra é {total_prata: .2f}")

elif categorias == "ouro":
    total_ouro = compra - (compra * 0.10)
    print(f"O valor da sua compra é {total_ouro: .2f}")

elif categorias == "diamante":
    total_diamante = compra - (compra * 0.15)
    print(f"O valor da sua compra é {total_diamante: .2f}")

else:
    print("Algo deu errado")