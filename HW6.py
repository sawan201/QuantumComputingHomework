# Codercise P.4.1

dev = qp.device("default.qubit", wires=5)
estimation_wires = [0, 1, 2]
target_wires = [3]


def prepare_eigenvector_superposition(alpha, beta):
    norm_squared = np.abs(alpha)**2 + np.abs(beta)**2
    norm = np.sqrt(norm_squared)
    state = np.array([alpha/norm, beta/norm])

    qp.MottonenStatePreparation(state, wires=target_wires)


@qp.qnode(dev)
def qpe(unitary):
    prepare_eigenvector_superposition(1/np.sqrt(2), 1/np.sqrt(2))

    qp.QuantumPhaseEstimation(
        unitary,
        target_wires=target_wires,
        estimation_wires=estimation_wires
    )

    return qp.probs(wires=estimation_wires)


U = qp.T.compute_matrix()
probs = qpe(U)

done = True


# Codercise P.4.2

dev = qp.device("default.qubit", wires=5)
estimation_wires = [0, 1, 2]
target_wires = [3, 4]


def prepare_eigenvector_superposition(alpha, beta, gamma, delta):
    norm_squared = (
        np.abs(alpha)**2 + np.abs(beta)**2
        + np.abs(gamma)**2 + np.abs(delta)**2
    )

    norm = np.sqrt(norm_squared)
    state = np.array([alpha/norm, beta/norm, gamma/norm, delta/norm])

    qp.MottonenStatePreparation(state, wires=target_wires)


@qp.qnode(dev)
def qpe(unitary):
    prepare_eigenvector_superposition(0.5, 0.5, 0.5, 0.5)

    qp.QuantumPhaseEstimation(
        unitary,
        target_wires=target_wires,
        estimation_wires=estimation_wires
    )

    return qp.probs(wires=estimation_wires)


U = qp.CZ.compute_matrix()
probs = qpe(U)

probability_100 = 0.25


# Codercise P.4.3

dev = qp.device("default.qubit", wires=6)
estimation_wires = [0, 1, 2, 3]
target_wires = [4, 5]


def prepare_eigenvector_superposition(alpha, beta, gamma, delta):
    norm_squared = (
        np.abs(alpha)**2 + np.abs(beta)**2
        + np.abs(gamma)**2 + np.abs(delta)**2
    )

    norm = np.sqrt(norm_squared)
    state = np.array([alpha/norm, beta/norm, gamma/norm, delta/norm])

    qp.MottonenStatePreparation(state, wires=target_wires)


@qp.qnode(dev)
def qpe(unitary):
    prepare_eigenvector_superposition(0.5, 0.5, 0.5, 0.5)

    qp.QuantumPhaseEstimation(
        unitary,
        target_wires=target_wires,
        estimation_wires=estimation_wires
    )

    return qp.probs(wires=estimation_wires)


U = qp.CRX.compute_matrix(0.1)
probs = qpe(U)

mystery_phase = np.argsort(probs)[-2] / 2**len(estimation_wires)

# Codercise G.1.1

n_bits = 4
dev = qp.device("default.qubit", wires=n_bits)


def oracle_matrix(combo):
    index = np.ravel_multi_index(combo, [2]*len(combo))
    my_array = np.identity(2**len(combo))
    my_array[index, index] = -1

    return my_array


@qp.qnode(dev)
def oracle_amp(combo):
    for wire in range(n_bits):
        qp.Hadamard(wires=wire)

    qp.QubitUnitary(oracle_matrix(combo), wires=range(n_bits))

    return qp.state()


# Codercise G.1.2a

n_bits = 4


def diffusion_matrix():
    N = 2**n_bits
    return 2*np.ones((N, N))/N - np.identity(N)


@qp.qnode(dev)
def difforacle_amp(combo):
    for wire in range(n_bits):
        qp.Hadamard(wires=wire)

    qp.QubitUnitary(oracle_matrix(combo), wires=range(n_bits))
    qp.QubitUnitary(diffusion_matrix(), wires=range(n_bits))

    return qp.state()


# Codercise G.1.2b

@qp.qnode(dev)
def two_difforacle_amp(combo):
    for wire in range(n_bits):
        qp.Hadamard(wires=wire)

    for _ in range(2):
        qp.QubitUnitary(oracle_matrix(combo), wires=range(n_bits))
        qp.QubitUnitary(diffusion_matrix(), wires=range(n_bits))

    return qp.state()

# Codercise G.2.1

n_bits = 5
dev = qp.device("default.qubit", wires=n_bits)


def oracle_matrix(combo):
    index = np.ravel_multi_index(combo, [2]*len(combo))
    my_array = np.identity(2**len(combo))
    my_array[index, index] = -1

    return my_array


def diffusion_matrix():
    psi_piece = (1 / 2**n_bits) * np.ones(2**n_bits)
    ident_piece = np.eye(2**n_bits)

    return 2 * psi_piece - ident_piece


@qp.qnode(dev)
def grover_circuit(combo, num_steps):
    for wire in range(n_bits):
        qp.Hadamard(wires=wire)

    for _ in range(num_steps):
        qp.QubitUnitary(oracle_matrix(combo), wires=range(n_bits))
        qp.QubitUnitary(diffusion_matrix(), wires=range(n_bits))

    return qp.state()


my_steps = 4

# Codercise G.3.1

n_bits = 5
query_register = list(range(n_bits))
aux = [n_bits]
all_wires = query_register + aux
dev = qp.device("default.qubit", wires=all_wires)


def oracle(combo):
    qp.MultiControlledX(
        wires=all_wires,
        control_values=combo
    )


# Codercise G.3.2

def hadamard_transform(my_wires):
    for wire in my_wires:
        qp.Hadamard(wires=wire)


def diffusion():
    hadamard_transform(query_register)

    qp.MultiControlledX(
        wires=query_register + aux,
        control_values=[0]*len(query_register)
    )

    hadamard_transform(query_register)


# Codercise G.3.3

@qp.qnode(dev)
def grover_circuit(combo):
    hadamard_transform(query_register)

    qp.PauliX(wires=aux[0])
    qp.Hadamard(wires=aux[0])

    oracle(combo)
    diffusion()

    return qp.probs(wires=query_register)

# Codercise G.4.1a

def grover_iter(combo, num_steps):
    n_bits = len(combo)
    query_register = list(range(n_bits))
    aux = [n_bits]
    all_wires = query_register + aux
    dev = qp.device("default.qubit", wires=all_wires)

    @qp.qnode(dev)
    def inner_circuit():
        hadamard_transform(query_register)

        qp.PauliX(wires=aux[0])
        qp.Hadamard(wires=aux[0])

        for _ in range(num_steps):
            oracle(combo)
            diffusion(n_bits)

        return qp.probs(wires=query_register)

    return inner_circuit()


# Codercise G.4.1b

n_list = range(3, 7)
opt_steps = []

for n_bits in n_list:
    combo = [0]*n_bits
    step_list = range(1, 10)

    probabilities = [
        grover_iter(combo, steps)[0]
        for steps in step_list
    ]

    opt_steps.append(local_max_arg(probabilities))

print("The optimal number of Grover steps for qubits in",
      [3, 4, 5, 6], "is", opt_steps, ".")


# Codercise G.4.2

grad = 0.5
intercept = -0.5

# Codercise G.5.1

n_bits = 5
query_register = list(range(n_bits))
aux = [n_bits]
all_wires = query_register + aux
dev = qp.device("default.qubit", wires=all_wires)


def oracle_multi(combos):
    for combo in combos:
        qp.MultiControlledX(
            wires=all_wires,
            control_values=combo
        )


# Codercise G.5.2a

n_bits = 5
query_register = list(range(n_bits))
aux = [n_bits]
all_wires = query_register + aux
dev = qp.device("default.qubit", wires=all_wires, shots=None)


def grover_iter_multi(combos, num_steps):

    @qp.qnode(dev)
    def inner_circuit():
        qp.PauliX(wires=n_bits)
        qp.Hadamard(wires=n_bits)
        hadamard_transform(query_register)

        for _ in range(num_steps):
            oracle_multi(combos)
            diffusion(n_bits)

        return qp.probs(wires=query_register)

    return inner_circuit()


# Codercise G.5.2b

m_list = range(3)
opt_steps = []

for m_bits in m_list:
    combos = [
        [int(s) for s in np.binary_repr(j, n_bits)]
        for j in range(2**m_bits)
    ]

    step_list = range(1, 10)

    probabilities = [
        sum(grover_iter_multi(combos, steps)[:2**m_bits])
        for steps in step_list
    ]

    opt_steps.append(local_max_arg(probabilities))

print("The optimal number of Grover steps for the number of solutions in",
      [1, 2, 4], "is", opt_steps, ".")


# Codercise G.5.3

grad = -0.5
intercept = 2
