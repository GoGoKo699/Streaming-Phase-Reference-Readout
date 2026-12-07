"""Check the concrete two-slot thermal detector records using NumPy.

Run: python verification/check_thermal_records.py
"""

from itertools import product

import numpy as np


PHI = 0.3
C = S = 1 / np.sqrt(2)
COLLISION = np.array(
    [[1, 0, 0, 0], [0, C, S, 0], [0, -S, C, 0], [0, 0, 0, 1]]
)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])


def output_amplitudes(phi):
    """Return weighted amplitudes and derivatives in order hidden, sensor, detector."""
    amplitude = np.zeros((4, 4, 8), dtype=complex)
    derivative = np.zeros_like(amplitude)
    for hidden, (bath_input_1, bath_input_2) in enumerate(product(range(2), repeat=2)):
        for ghz_bit in range(2):
            first = COLLISION[:, 2 * ghz_bit + bath_input_1].reshape(2, 2)
            second = COLLISION[:, 2 * ghz_bit + bath_input_2].reshape(2, 2)
            # The two hidden bath bits, GHZ bit, and token bit have total weight 1/16.
            slot_amplitude = np.einsum("ab,cd,e->acebd", first, second, np.ones(2))
            term = np.exp(2j * ghz_bit * phi) * slot_amplitude.reshape(4, 8) / 4
            amplitude[hidden] += term
            derivative[hidden] += 2j * ghz_bit * term
    return amplitude, derivative


def sensor_block(amplitude, derivative, effect):
    """Contract a detector effect in the order token, bath 1, bath 2."""
    state = np.einsum("hsa,ba,htb->st", amplitude, effect, amplitude.conj())
    one_side = np.einsum("hsa,ba,htb->st", derivative, effect, amplitude.conj())
    return state, one_side + one_side.conj().T


def block_information(state, derivative):
    """Unnormalized symmetric-logarithmic-derivative Fisher information."""
    eigenvalues, eigenvectors = np.linalg.eigh(state)
    slopes = eigenvectors.conj().T @ derivative @ eigenvectors
    denominators = eigenvalues[:, None] + eigenvalues[None, :]
    terms = np.divide(
        2 * np.abs(slopes) ** 2,
        denominators,
        out=np.zeros_like(denominators),
        where=denominators > 1e-12,
    )
    return terms.sum()


def sign_map(max_retained_charge, sign, angle=0):
    """Map a charge q and an incoming bit b to q+b, with its sign amplitude."""
    operator = np.zeros((max_retained_charge + 2, 2 * (max_retained_charge + 1)), complex)
    for q, b in product(range(max_retained_charge + 1), range(2)):
        operator[q + b, 2 * q + b] = sign**b * np.exp(-1j * angle * b) / np.sqrt(2)
    return operator


def sign_effects(width, resolve_final_charge=False, angle=0):
    """Yield all (first sign, second sign, effect) records, including every sector."""
    sectors = ((0, 1, 2),) if width == 2 else ((0, 1), (2,))
    for first_sign in (1, -1):
        first = sign_map(1, first_sign, angle)
        for sector in sectors:
            projection = np.diag([q in sector for q in range(3)])
            transfer = np.kron(projection @ first, np.eye(2))
            for second_sign in (1, -1):
                terminal = sign_map(2, second_sign, angle) @ transfer
                blocks = terminal.reshape(4, 1, 8) if resolve_final_charge else [terminal]
                for block in blocks:
                    effect = block.conj().T @ block
                    yield first_sign, second_sign, effect


def full_information(amplitude, derivative, effects):
    assert np.allclose(sum(effects), np.eye(8), rtol=0, atol=1e-13)
    return sum(
        block_information(*sensor_block(amplitude, derivative, effect))
        for effect in effects
    )


def thermal_parity_information(amplitude, derivative, width, angle):
    """Coarsen the flag-conditioned sensor signs to one parity bit."""
    axis = np.cos(angle) * X + np.sin(angle) * Y
    expectation = slope = 0
    for first_sign, second_sign, effect in sign_effects(width, angle=angle):
        first_sensor = C * axis + first_sign * S * Z
        second_sensor = C * axis + second_sign * S * Z
        parity = np.kron(first_sensor, second_sensor)
        state, tangent = sensor_block(amplitude, derivative, effect)
        expectation += np.trace(parity @ state).real
        slope += np.trace(parity @ tangent).real
    return slope**2 / (1 - expectation**2)


def main():
    amplitude, derivative = output_amplitudes(PHI)
    no_record = full_information(amplitude, derivative, [np.eye(8)])
    np.testing.assert_allclose(no_record, 8 / 5, rtol=0, atol=1e-12)
    print(f"No bath record: {no_record:.12f}")

    records = [
        (2, False, 1.9057334337301586),
        (1, False, 1.8707849556401104),
        (2, True, 2.090510265057217),
        (1, True, 2.0333503706238467),
    ]
    for width, terminal_charge, expected in records:
        effects = [effect for _, _, effect in sign_effects(width, terminal_charge)]
        information = full_information(amplitude, derivative, effects)
        np.testing.assert_allclose(information, expected, rtol=0, atol=1e-12)
        print(f"Width {width}, final charge recorded={terminal_charge}: {information:.12f}")

    quadrature = PHI - np.pi / 4
    for width, expected in ((2, 1), (1, 49 / 64)):
        information = thermal_parity_information(amplitude, derivative, width, quadrature)
        np.testing.assert_allclose(information, expected, rtol=0, atol=1e-12)
        print(f"Width {width}, coarse thermal parity: {information:.12f}")


if __name__ == "__main__":
    main()
