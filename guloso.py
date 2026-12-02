def guloso(precos):
    lucro = 0

    for i in range(1, len(precos)):
        if precos[i] > precos[i - 1]:
            lucro += precos[i] - precos[i - 1]

    return lucro