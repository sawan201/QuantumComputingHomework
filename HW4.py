# Codercise I.12.1

num_wires = 2
dev = qp.device("default.qubit", wires=num_wires)


@qp.qnode(dev)
def apply_cnot(basis_id):
    bits = [int(x) for x in np.binary_repr(basis_id, width=num_wires)]
    qp.BasisState(bits, wires=[0, 1])
    qp.CNOT(wires=[0, 1])

    return qp.state()


cnot_truth_table = {
    "00": "00",
    "01": "01",
    "10": "11",
    "11": "10"
}

for i in range(4):
    print(apply_cnot(i))


# Codercise I.12.2

dev = qp.device("default.qubit", wires=2)


@qp.qnode(dev)
def apply_h_cnot():
    qp.Hadamard(wires=0)
    qp.CNOT(wires=[0, 1])

    return qp.state()


print(apply_h_cnot())

state_status = "entangled"


# Codercise I.12.3

dev = qp.device("default.qubit", wires=3)


@qp.qnode(dev)
def controlled_rotations(theta, phi, omega):
    qp.Hadamard(wires=0)
    qp.CRX(theta, wires=[0, 1])
    qp.CRY(phi, wires=[1, 2])
    qp.CRZ(omega, wires=[2, 0])

    return qp.probs(wires=[0, 1, 2])


theta, phi, omega = 0.1, 0.2, 0.3
print(controlled_rotations(theta, phi, omega))


# Codercise I.13.1

dev = qp.device("default.qubit", wires=2)

phi, theta, omega = 1.2, 2.3, 3.4


@qp.qnode(dev)
def true_cz(phi, theta, omega):
    prepare_states(phi, theta, omega)
    qp.CZ(wires=[0, 1])

    return qp.state()


@qp.qnode(dev)
def imposter_cz(phi, theta, omega):
    prepare_states(phi, theta, omega)

    qp.Hadamard(wires=1)
    qp.CNOT(wires=[0, 1])
    qp.Hadamard(wires=1)

    return qp.state()


print(f"True CZ output state {true_cz(phi, theta, omega)}")
print(f"Imposter CZ output state {imposter_cz(phi, theta, omega)}")


# Codercise I.13.2

dev = qp.device("default.qubit", wires=2)

phi, theta, omega = 1.2, 2.3, 3.4


@qp.qnode(dev)
def apply_swap(phi, theta, omega):
    prepare_states(phi, theta, omega)
    qp.SWAP(wires=[0, 1])

    return qp.state()


@qp.qnode(dev)
def apply_swap_with_cnots(phi, theta, omega):
    prepare_states(phi, theta, omega)

    qp.CNOT(wires=[0, 1])
    qp.CNOT(wires=[1, 0])
    qp.CNOT(wires=[0, 1])

    return qp.state()


print(f"Regular SWAP state = {apply_swap(phi, theta, omega)}")
print(f"CNOT SWAP state = {apply_swap_with_cnots(phi, theta, omega)}")


# Codercise I.13.3

dev = qp.device("default.qubit", wires=3)

phi, theta, omega = 1.2, 2.3, 3.4


@qp.qnode(dev)
def no_swap(phi, theta, omega):
    prepare_states(phi, theta, omega)

    return qp.state()


@qp.qnode(dev)
def controlled_swap(phi, theta, omega):
    prepare_states(phi, theta, omega)

    qp.Toffoli(wires=[0, 1, 2])
    qp.Toffoli(wires=[0, 2, 1])
    qp.Toffoli(wires=[0, 1, 2])

    return qp.state()


print(no_swap(phi, theta, omega))
print(controlled_swap(phi, theta, omega))


# Codercise I.13.4

dev = qp.device("default.qubit", wires=4)


@qp.qnode(dev)
def four_qubit_mcx():
    qp.Hadamard(wires=0)
    qp.Hadamard(wires=1)
    qp.Hadamard(wires=2)

    qp.MultiControlledX(
        wires=[0, 1, 2, 3],
        control_values=[0, 0, 1]
    )

    return qp.state()


print(four_qubit_mcx())


# Codercise I.13.5

dev = qp.device("default.qubit", wires=5)


@qp.qnode(dev)
def four_qubit_mcx_only_tofs():
    qp.PauliX(wires=0)
    qp.PauliX(wires=1)
    qp.PauliX(wires=2)

    qp.Toffoli(wires=[0, 1, 3])
    qp.Toffoli(wires=[2, 3, 4])
    qp.Toffoli(wires=[0, 1, 3])

    return qp.state()


print(four_qubit_mcx_only_tofs())


# Codercise I.14.1

dev = qp.device("default.qubit", wires=2)


@qp.qnode(dev)
def prepare_psi_plus():
    qp.Hadamard(wires=0)
    qp.CNOT(wires=[0, 1])

    return qp.state()


@qp.qnode(dev)
def prepare_psi_minus():
    qp.Hadamard(wires=0)
    qp.CNOT(wires=[0, 1])
    qp.PauliZ(wires=0)

    return qp.state()


@qp.qnode(dev)
def prepare_phi_plus():
    qp.Hadamard(wires=0)
    qp.CNOT(wires=[0, 1])
    qp.PauliX(wires=1)

    return qp.state()


@qp.qnode(dev)
def prepare_phi_minus():
    qp.Hadamard(wires=0)
    qp.CNOT(wires=[0, 1])
    qp.PauliX(wires=1)
    qp.PauliZ(wires=0)

    return qp.state()


psi_plus = prepare_psi_plus()
psi_minus = prepare_psi_minus()
phi_plus = prepare_phi_plus()
phi_minus = prepare_phi_minus()

print(f"|ψ_+> = {psi_plus}")
print(f"|ψ_-> = {psi_minus}")
print(f"|ϕ_+> = {phi_plus}")
print(f"|ϕ_-> = {phi_minus}")


# Codercise I.14.2

dev = qp.device("default.qubit", wires=3)

state = [0, 1]


@qp.qnode(dev)
def apply_control_sequence(state):
    if state[0] == 1:
        qp.PauliX(wires=0)
    if state[1] == 1:
        qp.PauliX(wires=1)

    qp.PauliX(wires=2)
    qp.Hadamard(wires=2)

    # Apply X when the control state is 01
    qp.ctrl(
        qp.PauliX,
        control=[0, 1],
        control_values=[0, 1]
    )(wires=2)

    # Apply Z when the control state is 10
    qp.ctrl(
        qp.PauliZ,
        control=[0, 1],
        control_values=[1, 0]
    )(wires=2)

    # Apply Y when the control state is 11
    qp.ctrl(
        qp.PauliY,
        control=[0, 1],
        control_values=[1, 1]
    )(wires=2)

    return qp.state()


print(apply_control_sequence(state))


# Codercise A.1.1

n_bits = 4
dev = qp.device("default.qubit", wires=n_bits)


@qp.qnode(dev)
def naive_circuit():
    for wire in range(n_bits):
        qp.Hadamard(wires=wire)

    return qp.probs(wires=range(n_bits))


# Codercise A.2.1

def oracle_matrix(combo):
    index = np.ravel_multi_index(combo, [2]*len(combo))
    my_array = np.identity(2**len(combo))

    my_array[index, index] = -1

    return my_array


# Codercise A.2.2

n_bits = 4
dev = qp.device("default.qubit", wires=n_bits)


@qp.qnode(dev)
def oracle_circuit(combo):
    for wire in range(n_bits):
        qp.Hadamard(wires=wire)

    qp.QubitUnitary(oracle_matrix(combo), wires=range(n_bits))

    return qp.probs(wires=range(n_bits))


# Codercise A.3.1

n_bits = 4
dev = qp.device("default.qubit", wires=n_bits)


@qp.qnode(dev)
def pair_circuit(x_tilde, combo):
    for i in range(n_bits-1):
        if x_tilde[i] == 1:
            qp.PauliX(wires=i)

    qp.Hadamard(wires=n_bits-1)
    qp.QubitUnitary(oracle_matrix(combo), wires=range(n_bits))
    qp.Hadamard(wires=n_bits-1)

    return qp.probs(wires=n_bits-1)


# Codercise A.3.2

def pair_lock_picker(trials):
    x_tilde_strs = [np.binary_repr(n, n_bits-1) for n in range(2**(n_bits-1))]
    x_tildes = [[int(s) for s in x_tilde_str] for x_tilde_str in x_tilde_strs]

    test_numbers = []

    for trial in range(trials):
        combo = secret_combo(n_bits)
        counter = 0

        for x_tilde in x_tildes:
            counter += 1

            probs = pair_circuit(x_tilde, combo)

            if np.isclose(probs[1], 1):
                break

        test_numbers.append(counter)

    return sum(test_numbers)/trials


trials = 500
output = pair_lock_picker(trials)

print(f"For {n_bits} bits, it takes", output, "pair tests on average.")


# Codercise A.4.1

n_bits = 4
dev = qp.device("default.qubit", wires=n_bits)


def multisol_oracle_matrix(combos):
    indices = [np.ravel_multi_index(combo, [2]*len(combo)) for combo in combos]

    my_array = np.identity(2**n_bits)

    for index in indices:
        my_array[index, index] = -1

    return my_array


@qp.qnode(dev)
def multisol_pair_circuit(x_tilde, combos):
    for i in range(n_bits-1):
        if x_tilde[i] == 1:
            qp.PauliX(wires=i)

    qp.Hadamard(wires=n_bits-1)
    qp.QubitUnitary(multisol_oracle_matrix(combos), wires=range(n_bits))
    qp.Hadamard(wires=n_bits-1)

    return qp.probs(wires=n_bits-1)


# Codercise A.4.2

def parity_checker(combos):
    parity = 0

    x_tilde_strs = [np.binary_repr(n, n_bits-1) for n in range(2**(n_bits-1))]
    x_tildes = [[int(s) for s in x_tilde_str] for x_tilde_str in x_tilde_strs]

    for x_tilde in x_tildes:
        probs = multisol_pair_circuit(x_tilde, combos)

        if np.isclose(probs[1], 1):
            parity = (parity + 1) % 2

    return parity


# Codercise A.5.1

n_bits = 4
dev = qp.device("default.qubit", wires=n_bits)


@qp.qnode(dev)
def hoh_circuit(combo):
    for wire in range(n_bits):
        qp.Hadamard(wires=wire)

    qp.QubitUnitary(oracle_matrix(combo), wires=range(n_bits))

    for wire in range(n_bits):
        qp.Hadamard(wires=wire)

    return qp.probs(wires=range(n_bits))


# Codercise A.6.1

n_bits = 4
dev = qp.device("default.qubit", wires=n_bits)


@qp.qnode(dev)
def multisol_hoh_circuit(combos):
    for wire in range(n_bits):
        qp.Hadamard(wires=wire)

    qp.QubitUnitary(multisol_oracle_matrix(combos), wires=range(n_bits))

    for wire in range(n_bits):
        qp.Hadamard(wires=wire)

    return qp.probs(wires=range(n_bits))


# Codercise A.6.2

def deutsch_jozsa(promise_var):
    if promise_var == 0:
        how_many = 2**(n_bits - 1)
    else:
        how_many = np.random.choice([0, 2**n_bits])

    combos = multisol_combo(n_bits, how_many)

    probs = multisol_hoh_circuit(combos)

    if np.isclose(probs[0], 1):
        return 1
    else:
        return 0
