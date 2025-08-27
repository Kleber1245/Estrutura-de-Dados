lista_nomes = ["Ana", "Bruno", "Amanda", "Carlos", "Antônio"]
nomes_com_a = []
for nome in lista_nomes:
    if nome.lower().startswith('a'):
        nomes_com_a.append(nome)
print(f"Nomes que começam com 'A': {nomes_com_a}")