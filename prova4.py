def media(a, b, c):
    return (a + b + c) / 3


numero1 = float(input("Digite o primeiro número: "))
numero2 = float(input("Digite o segundo número: "))
numero3 = float(input("Digite o terceiro número: "))

resultado = media(numero1, numero2, numero3)
print(f"A média é: {resultado:.2f}")