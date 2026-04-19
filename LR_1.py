def neuron(inputs, weights, bias):
    # Обчислення зваженої суми: v = x1*w1 + x2*w2 + ... + bias
    weighted_sum = sum(x * w for x, w in zip(inputs, weights)) + bias
    # Функція активації (Step function)
    return 1 if weighted_sum > 0 else 0

def and_gate(x1, x2):
    # Згідно з методичкою: w1=1, w2=1, bias=-3/2
    return neuron([x1, x2], [1, 1], -1.5)

def or_gate(x1, x2):
    # Згідно з методичкою: w1=1, w2=1, bias=-1/2
    return neuron([x1, x2], [1, 1], -0.5)

def xor_gate(x1, x2):
    # XOR реалізується через комбінацію:
    # y1 = x1 OR x2
    # y2 = x1 AND x2
    # y = y1 - y2 > 0.5 (фактично це y1 AND (NOT y2))
    # Але згідно з рис. 2 та таблицею в лабі, ми шукаємо лінію в просторі (y1, y2)
    y1 = or_gate(x1, x2)
    y2 = and_gate(x1, x2)
    
    # Для виходу XOR у просторі (y1, y2): ваги [1, -1], поріг -0.5
    # Це відповідає лінії g(y) = y1 - y2 - 0.5
    return neuron([y1, y2], [1, -1], -0.5)

# Тестування
print("x1 x2 | XOR")
print("-----------")
for x1, x2 in [(0,0), (0,1), (1,0), (1,1)]:
    print(f"{x1}  {x2}  |  {xor_gate(x1, x2)}")
