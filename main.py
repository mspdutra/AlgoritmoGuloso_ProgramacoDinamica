from guloso import guloso
from bottom_up import bottom_up

precos = [7, 1, 5, 3, 6, 4]

print("Preços:", precos)
print("Lucro máximo - Guloso:", guloso(precos))
print("Lucro máximo - Bottom-up:", bottom_up(precos))