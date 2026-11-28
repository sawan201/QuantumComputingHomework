# Codercise F.1.1

def coefficients_to_values(coefficients):
    return np.fft.fft(coefficients)


A = [4, 3, 2, 1]
print(coefficients_to_values(A))


# Codercise F.1.2

def values_to_coefficients(values):
    return np.fft.ifft(values)


A = [10.+0.j, 2.-2.j, 2.+0.j, 2.+2.j]
print(values_to_coefficients(A))


# Codercise F.1.3

def nearest_power_of_2(x):
    power = 1

    while power < x:
        power *= 2

    return power


# Codercise F.1.4

def fft_multiplication(poly_a, poly_b):
    # Calculate the number of values required
    n = len(poly_a) + len(poly_b) - 1

    # Find the nearest power of 2
    N = nearest_power_of_2(n)

    # Pad both polynomials with zeros
    poly_a = np.pad(poly_a, (0, N - len(poly_a)))
    poly_b = np.pad(poly_b, (0, N - len(poly_b)))

    # Convert to value representation
    values_a = coefficients_to_values(poly_a)
    values_b = coefficients_to_values(poly_b)

    # Multiply element-wise
    product_values = values_a * values_b

    # Convert back to coefficient representation
    return values_to_coefficients(product_values)

# Codercise F.2.1

num_wires = 1
dev = qp.device("default.qubit", wires=num_wires)


@qp.qnode(dev)
def one_qubit_QFT(basis_id):
    bits = [int(x) for x in np.binary_repr(basis_id, width=1)]
    qp.BasisState(bits, wires=[0])

    qp.Hadamard(wires=0)

    return qp.state()


# Codercise F.2.2

num_wires = 2
dev = qp.device("default.qubit", wires=num_wires)


@qp.qnode(dev)
def two_qubit_QFT(basis_id):
    bits = [int(x) for x in np.binary_repr(basis_id, width=2)]
    qp.BasisState(bits, wires=[0, 1])

    QFT = np.array([
        [1,  1,  1,  1],
        [1,  1j, -1, -1j],
        [1, -1,  1, -1],
        [1, -1j, -1,  1j]
    ]) / 2

    qp.QubitUnitary(QFT, wires=[0, 1])

    return qp.state()


# Codercise F.2.3

num_wires = 2
dev = qp.device("default.qubit", wires=num_wires)


@qp.qnode(dev)
def decompose_two_qubit_QFT(basis_id):
    bits = [int(x) for x in np.binary_repr(basis_id, width=2)]
    qp.BasisState(bits, wires=[0, 1])

    qp.Hadamard(wires=0)
    qp.ControlledPhaseShift(np.pi / 2, wires=[0, 1])
    qp.Hadamard(wires=1)
    qp.SWAP(wires=[0, 1])

    return qp.state()

# Codercise F.3.1

num_wires = 3
dev = qp.device("default.qubit", wires=num_wires)


@qp.qnode(dev)
def three_qubit_QFT(basis_id):
    bits = [int(x) for x in np.binary_repr(basis_id, width=3)]
    qp.BasisState(bits, wires=[0, 1, 2])

    qp.Hadamard(wires=0)
    qp.ControlledPhaseShift(np.pi/2, wires=[0, 1])
    qp.ControlledPhaseShift(np.pi/4, wires=[0, 2])

    qp.Hadamard(wires=1)
    qp.ControlledPhaseShift(np.pi/2, wires=[1, 2])

    qp.Hadamard(wires=2)

    qp.SWAP(wires=[0, 2])

    return qp.state()


# Codercise F.3.2

dev = qp.device("default.qubit", wires=4)


def swap_bits(n_qubits):
    for i in range(n_qubits//2):
        qp.SWAP(wires=[i, n_qubits-i-1])


@qp.qnode(dev)
def qft_node(basis_id, n_qubits):
    bits = [int(x) for x in np.binary_repr(basis_id, width=n_qubits)]
    qp.BasisState(bits, wires=range(n_qubits))

    swap_bits(n_qubits)

    return qp.state()


# Codercise F.3.3

dev = qp.device("default.qubit", wires=4)


def qft_rotations(n_qubits):
    for i in range(n_qubits):
        qp.Hadamard(wires=i)

        for j in range(i+1, n_qubits):
            qp.ControlledPhaseShift(
                np.pi/2**(j-i), wires=[i, j]
            )


@qp.qnode(dev)
def qft_node(basis_id, n_qubits):
    bits = [int(x) for x in np.binary_repr(basis_id, width=n_qubits)]
    qp.BasisState(bits, wires=range(n_qubits))

    qft_rotations(n_qubits)
    swap_bits(n_qubits)

    return qp.state()


# Codercise F.3.4

dev = qp.device("default.qubit", wires=4)


def qft_recursive_rotations(n_qubits, wire=0):
    if wire == n_qubits:
        return

    qp.Hadamard(wires=wire)

    for j in range(wire+1, n_qubits):
        qp.ControlledPhaseShift(
            np.pi/2**(j-wire), wires=[wire, j]
        )

    qft_recursive_rotations(n_qubits, wire+1)


@qp.qnode(dev)
def qft_node(basis_id, n_qubits):
    bits = [int(x) for x in np.binary_repr(basis_id, width=n_qubits)]
    qp.BasisState(bits, wires=range(n_qubits))

    qft_recursive_rotations(n_qubits)
    swap_bits(n_qubits)

    return qp.state()


# Codercise F.3.5

dev = qp.device("default.qubit", wires=4)


@qp.qnode(dev)
def pennylane_qft(basis_id, n_qubits):
    bits = [int(x) for x in np.binary_repr(basis_id, width=n_qubits)]
    qp.BasisState(bits, wires=range(n_qubits))

    qp.QFT(wires=range(n_qubits))

    return qp.state()

# Codercise P.1.1

dev = qp.device("default.qubit", wires=2)


@qp.qnode(dev)
def guess_the_unitary(unitary):
    qp.Hadamard(wires=0)

    qp.ControlledQubitUnitary(unitary, wires=[0, 1])

    qp.Hadamard(wires=0)

    return qp.probs(wires=[0])


U = qp.PauliZ.compute_matrix()

print(guess_the_unitary(U))


# Codercise P.1.2

dev = qp.device("default.qubit", wires=2)


@qp.qnode(dev)
def phase_kickback_X(eigenvector):
    # Prepare the eigenvector
    if eigenvector == "minus":
        qp.PauliX(wires=1)

    qp.Hadamard(wires=1)

    # Phase kickback
    qp.Hadamard(wires=0)
    qp.CNOT(wires=[0, 1])
    qp.Hadamard(wires=0)

    return qp.probs(wires=[0])


print(phase_kickback_X("plus"))
print(phase_kickback_X("minus"))

eigenvalue_of_X_plus = 1
eigenvalue_of_X_minus = -1

done = True

# Codercise P.3.1

dev = qp.device("default.qubit", wires=10)


def fractional_binary_to_decimal(binary_fraction, wires):
    return float(binary_fraction / 2**len(wires))


def phase_window(probs, estimation_wires):
    indices = np.argsort(probs)

    bound_1 = fractional_binary_to_decimal(
        indices[-2], estimation_wires
    )
    bound_2 = fractional_binary_to_decimal(
        indices[-1], estimation_wires
    )

    return (bound_1, bound_2)


estimation_wires = range(0, 3)
target_wires = [9]

U = np.array([[1, 0], [0, np.exp(2*np.pi*1j/7)]])

probs = qpe(U, estimation_wires, target_wires)

print(phase_window(probs, estimation_wires))

done = True


# Codercise P.3.2

dev = qp.device("default.qubit", wires=10)


def estimates_array(unitary):
    estimates = []
    target_wires = [9]

    for n in range(2, 10):
        estimation_wires = range(n)
        probs = qpe(unitary, estimation_wires, target_wires)
        estimates.append(phase_window(probs, estimation_wires))

    return estimates


U = np.array([[1, 0], [0, np.exp(2*np.pi*1j/7)]])

estimates_array(U)
