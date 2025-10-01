# Peça ao usuário para digitar 3 notas e armazene em uma lista. Depois, calcule a média dessas notas.
nota01 = float(input("Digite a sua primeira nota: "))
nota02 = float(input("Digite a sua segunda nota: "))
nota03 = float(input("Digite a sua terceira nota: "))
list = [nota01,  nota02,  nota03]
media = (nota01+nota02+nota03)/3
print("Sua média foi" ,media)