def pesquisa_binaria(lista, item):
    # Os valores baixo e alto indicam em qual parte da lista você fará a busca.
    baixo = 0
    alto = len(lista) - 1

    # Enquanto você não reduzir a questão a um único elemento.
    while baixo <= alto:
        # ... verificando o elemento central.
        meio = (baixo + alto) // 2
        chute = lista[meio]

        # Acha o item.
        if chute == item:
            return meio
        
        #O chute foi muito alto.
        if chute > item:
            alto = meio - 1

        # O chute foi muito baixo.
        else:
            baixo = meio + 1
    
    # O item não existe.
    return None

# Vamos testa-lo
minha_lista = [1, 3, 5, 7, 9]

# Lembre-se, as listas começam no 0. O próximo endereço tem índice 1.
print(pesquisa_binaria(minha_lista, 3)) # => 1
# "None" significa nulo em Python. Ele indica que o item não foi encontrado
print(pesquisa_binaria(minha_lista, -1)) # => None
