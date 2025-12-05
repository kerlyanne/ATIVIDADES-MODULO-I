num=float(input("Digite um número:"))
if num>0:
    print("O número é positivo.")
elif num==0:
    print("O número é zero.")
else:
    print("O número é negativo.")

idade= int(input("Digite sua idade:"))
if idade>=25:
    print("Maior de idade.")
else:
    print("Menor de idade.")

nota=float(input("Digite sua nota:"))
if nota>=7:
    print("Aprovado")
elif nota>=5:
    print("Recuperção")
else:
    print("reprovado")

num=int(input("Digite um número:"))
if num >0:
    print("Número positivo.")
elif num ==0:
    print("Número é zero.")
else:
    print("Número negativo.")
    if num %2==0:
        print("Número par.")
    else:
        print("Número ímpar.")
        if num %5==0:
            print("O numero é múltiplo de 5.")
        else:
            print("o numero não é multiplo de 5.")


cor = input("Digite a cor ( verde, amarelo, vermelho):").lower()
if cor =="verde":
    print("Siga")
elif cor=="amarelo":
    print("Atenção")
elif cor =="vermelho":
    print("pare")
else:
    print("cor inválida.")


idade= int(input("Digite sua idade:")) 
if idade>=25:
    hab=input("tem habilitação? (sim/não)").lower()
    if hab=="sim":
        print("Pode dirigir.")
    else:
        print("Não pode dirigir.")
else:
    print("Menor de idade, não pode dirigir.")


print("par") if int(input("Digite um número:"))%2==0 else print("ímpar")


num=int(input("Digite um número:"))
if 10<=num<=20:
    print("Está entre 10 e 20.")


a=float(input("Primeiro número:"))
b=float(input("Segundo número:"))
c=float(input("Terceiro número:"))
if a>=b and a>=c:
    maior=a
elif b>=a and b>=c:
    maior=b
else:
    maior=c
print(f"O maior número é {maior}.")


usuario=input("Usuario:")
senha=input("Senha:")
if usuario=="admin" and senha=="1234":
    print("Acesso permitido.")
else:
    print("Acesso negado.")
