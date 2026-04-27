# Exercicio 03 - Capitulo 2: Exercício 3: 
# Escreva um programa que solicite ao usuário as horas e o valor da taxa por horas para calcular o valor a ser pago por horas de serviço.
# Digite as horas: 35
# Digite a taxa: 2.75
# Valor a ser pago: 96.25


horas = int(input('Digite o número de horas\n'))
taxa = float(input('Digite a taxa por hora\n'))
valor = horas * taxa
print('Valor a ser pago: ', valor)