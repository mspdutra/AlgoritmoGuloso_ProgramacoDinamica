from guloso import guloso
from bottom_up import bottom_up

precos = [2, 8, 1, 9, 3, 7]

print("Preços:", precos)
print("Lucro máximo - Guloso:", guloso(precos))
print("Lucro máximo - Bottom-up:", bottom_up(precos))