notas = []
while True:
    nota = float(input("Digite uma nota (-1 para sair): "))
    if nota == -1:
        break
    notas.append(nota)

# a) Quantidade de valores lidos
print(f"Quantidade de valores lidos: {len(notas)}")

# b) Valores na ordem em que foram informados
print("Valores na ordem:", notas)

# c) Valores na ordem inversa
print("Valores na ordem inversa:")
for nota in reversed(notas):
    print(nota)

# d) Soma dos valores
soma = sum(notas)
print(f"Soma dos valores: {soma}")

# e) Média dos valores
media = soma / len(notas)
print(f"Média dos valores: {media}")

# f) Quantidade de valores acima da média
acima_media = len([nota for nota in notas if nota > media])
print(f"Quantidade de valores acima da média: {acima_media}")

# g) Quantidade de valores abaixo de 7
abaixo_7 = len([nota for nota in notas if nota < 7])
print(f"Quantidade de valores abaixo de 7: {abaixo_7}")

# h) Mensagem de encerramento
print("Programa encerrado!")