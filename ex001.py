# pegando as notas dos alunos
n1 = float(input('Digite a nota do primeiro bimestre: '))
n2 = float(input('Digite a nota do segundo bimestre: '))
n3 = float(input('Digite a nota do terceiro bimestre: '))


#Calculo dos 3 valores recebidos
media = float((n1+n2+n3) / 3)

#condição para aprovação/reprovação
if media >=7:

    print ('Passou de ano! Sua nota é: ',media)
else: 

    print ('Você não atingiu a média anual, vamos trabalhar juntos para melhorar este ano!',media)
