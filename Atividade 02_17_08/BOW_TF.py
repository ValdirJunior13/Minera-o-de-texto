frases = [
    "A inteligência artificial transforma o mundo",
    "O mundo utiliza inteligência e tecnologia",
    "A tecnologia transforma empresas e pessoas",
    "Pessoas utilizam inteligência artificial"
]


def tokenizar(frase):
    """
    Converte a frase para minúsculas, remove pontuações
    e separa o texto em palavras.
    """
    frase = frase.lower()
    frase_limpa = ""

    for caractere in frase:
        if caractere.isalnum() or caractere.isspace():
            frase_limpa += caractere

    return frase_limpa.split()


def criar_vocabulario(frases):
    """
    Cria uma lista contendo todas as palavras únicas.
    """
    vocabulario = []

    for frase in frases:
        palavras = tokenizar(frase)

        for palavra in palavras:
            if palavra not in vocabulario:
                vocabulario.append(palavra)

    vocabulario.sort()
    return vocabulario


def calcular_bow(frase, vocabulario):
    """
    Conta quantas vezes cada palavra do vocabulário
    aparece na frase.
    """
    palavras = tokenizar(frase)
    vetor_bow = []

    for termo in vocabulario:
        quantidade = 0

        for palavra in palavras:
            if palavra == termo:
                quantidade += 1

        vetor_bow.append(quantidade)

    return vetor_bow


def calcular_tf(frase, vocabulario):
    """
    Calcula o TF de cada palavra:

    TF = quantidade de ocorrências do termo /
         quantidade total de palavras da frase
    """
    palavras = tokenizar(frase)
    vetor_tf = []
    total_palavras = len(palavras)

    for termo in vocabulario:
        quantidade = 0

        for palavra in palavras:
            if palavra == termo:
                quantidade += 1

        if total_palavras > 0:
            tf = quantidade / total_palavras
        else:
            tf = 0

        vetor_tf.append(tf)

    return vetor_tf

vocabulario = criar_vocabulario(frases)

print("VOCABULÁRIO")
print(vocabulario)

print("\nRESULTADOS")

for indice in range(len(frases)):
    frase = frases[indice]

    bow = calcular_bow(frase, vocabulario)
    tf = calcular_tf(frase, vocabulario)

    print("\nFrase", indice + 1, ":", frase)
    print("BoW:", bow)

    print("TF: ", end="[")

    for posicao in range(len(tf)):
        print(f"{tf[posicao]:.3f}", end="")

        if posicao < len(tf) - 1:
            print(", ", end="")

    print("]")