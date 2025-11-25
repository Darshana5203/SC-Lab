# AND Gate using MP Neuron Model
def mp_neuron(x1, x2, w1, w2, theta):
    summation = w1*x1 + w2*x2
    return 1 if summation >= theta else 0

print("AND Gate Output:")
for x1 in [0,1]:
    for x2 in [0,1]:
        print(x1, x2, "=>", mp_neuron(x1, x2, 1, 1, 2))

# OR Gate using MP Neuron Model
def mp_neuron(x1, x2, w1, w2, theta):
    summation = w1*x1 + w2*x2
    return 1 if summation >= theta else 0

print("OR Gate Output:")
for x1 in [0,1]:
    for x2 in [0,1]:
        print(x1, x2, "=>", mp_neuron(x1, x2, 1, 1, 1))

# NOR Gate using MP Neuron Model
def mp_neuron(x1, x2, w1, w2, theta):
    summation = w1*x1 + w2*x2
    return 1 if summation >= theta else 0

print("NOR Gate Output:")
for x1 in [0,1]:
    for x2 in [0,1]:
        print(x1, x2, "=>", mp_neuron(x1, x2, -1, -1, -0.5))

# XOR Gate using MP Neuron (2-layer network)
def mp_neuron(x1, x2, w1, w2, theta):
    summation = w1*x1 + w2*x2
    return 1 if summation >= theta else 0

def xor_mp(x1, x2):
    OR = mp_neuron(x1, x2, 1, 1, 1)
    AND = mp_neuron(x1, x2, 1, 1, 2)
    NOT_AND = 1 - AND
    XOR = mp_neuron(OR, NOT_AND, 1, 1, 2)
    return XOR

print("XOR Gate Output:")
for x1 in [0,1]:
    for x2 in [0,1]:
        print(x1, x2, "=>", xor_mp(x1, x2))