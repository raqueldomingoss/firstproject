nome = input("Digite seu nome:\n ")

print("Olá ",nome,"Seja bem vindo ao nosso sistema!\n")

# pegando as notas dos alunos
n1 = float(input("Digite a nota do primeiro bimestre: \n"))
n2 = float(input("Digite a nota do segundo bimestre: \n"))
n3 = float(input("Digite a nota do terceiro bimestre: \n"))


#Calculo dos 3 valores recebidos
media = float((n1+n2+n3) / 3)

#condição para aprovação/reprovação
if media >=7:

    print ('{} você passou de ano! Sua nota é: {:.1f}\n'.format(nome,media))
else: 

    print ('{} você não atingiu a média anual, vamos trabalhar juntos para melhorar este ano! Sua nota é: {:.f}\n'.format(nome,media))


