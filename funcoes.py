def calcular_media_art(num1,num2,num3):
    return(num1 + num2 + num3)/3


def area_quadrado(lado):
    return lado **2


def numero_dobro(numero):
    return numero * 2


numero = int(input("Digite um número: "))

resultado = numero_dobro(numero)

print(f"O dobro de {numero} é {resultado}")


def func_gra(num):
    if num < 10:
        return "pequeno"
    elif num >= 10 and num <20:
        return "medio"
    

    elif num >= 20:
        return "grande"
    else:
        return"negativo"
    
