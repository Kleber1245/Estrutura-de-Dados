numero = int(input("Digite um número inteiro: "))
if numero <= 1:
    print(f"O número {numero} não é primo.")
else:
    e_primo = True
    for i in range(2, int(numero**0.5) + 1):
        if numero % i == 0:
            e_primo = False
            break
    if e_primo:
        print(f"O número {numero} é primo.")
    else:
        print(f"O número {numero} não é primo.")