#!python3

texto = "sua idade é... "
idade = 5
print(texto + str(idade))

print(__name__) # rodando direto mostra __main__ e importado mostra primeira_parte_aula

if __name__ == "__main__": # só roda quando executo esse arquivo direto, importando no main não roda
    print("rodei o primeira_parte direto")
