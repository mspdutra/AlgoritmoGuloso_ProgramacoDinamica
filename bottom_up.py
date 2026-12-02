def bottom_up(precos):
    n = len(precos)

    if n == 0:
        return 0

    dp = [[0, 0] for _ in range(n)]

    dp[0][0] = 0
    dp[0][1] = -precos[0]

    for i in range(1, n):
        # Sem possuir uma ação
        dp[i][0] = max(dp[i-1][0],
                       dp[i-1][1] + precos[i])

        # Possuindo uma ação
        dp[i][1] = max(dp[i-1][1],
                       dp[i-1][0] - precos[i])

    return dp[n-1][0]