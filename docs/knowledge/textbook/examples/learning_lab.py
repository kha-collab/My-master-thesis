"""Small bilingual textbook demonstrations using fabricated values only.

Run with Python 3.9+ without additional packages.
以 Python 3.9 以上執行，範例只使用虛構資料，無須安裝其他套件。
"""

from hashlib import sha256
from math import cos, isclose, log10, pi, sqrt


def nernst_potassium(outside: float, inside: float) -> float:
    """Return the illustrative potassium equilibrium voltage at 37 °C in mV."""
    return 61.5 * log10(outside / inside)


def decode_millivolts(count: int, baseline: int, gain: float) -> float:
    """Convert a fabricated ADC count using counts per millivolt."""
    return (count - baseline) / gain


def root_mean_square(samples: list[float]) -> float:
    """Take the square root of the mean of the squared samples."""
    return sqrt(sum(value**2 for value in samples) / len(samples))


def valid_cross_correlation(trace: list[int], kernel: list[int]) -> list[int]:
    """Slide a filter over complete windows at stride one."""
    width = len(kernel)
    result = []
    for start in range(len(trace) - width + 1):
        # Multiply at corresponding positions and add. / 對應位置相乘後相加。
        window = trace[start : start + width]
        result.append(sum(sample * weight for sample, weight in zip(window, kernel)))
    return result


def demonstrate_signal_and_model() -> None:
    print(f"E_K at 4 mmol/L: {nernst_potassium(4, 140):.2f} mV")
    print(f"E_K at 8 mmol/L: {nernst_potassium(8, 140):.2f} mV")
    reference = decode_millivolts(500, 0, 1000)
    alternate = decode_millivolts(500, 0, 200)
    print(f"500 counts: {reference:.2f} mV and {alternate:.2f} mV")
    print(f"RMS of [1, -1, 2, -2]: {root_mean_square([1, -1, 2, -2]):.4f}")
    # Two cosines agree at the sample instants in this constructed example.
    # 此虛構範例的兩個餘弦波在取樣時點具有相同數值。
    same_samples = all(
        isclose(cos(2 * pi * 160 * n / 250), cos(2 * pi * 90 * n / 250),
                rel_tol=0.0, abs_tol=1e-12)
        for n in range(12)
    )
    print(f"160 Hz / 90 Hz cosine samples agree at 250 Hz: {same_samples}")
    scores = valid_cross_correlation([0, 2, 8, 3, 1], [-1, 0, 1])
    print(f"Time filter output: {scores}")


def demonstrate_integrity() -> None:
    # The table displays the same way even though the line endings differ.
    # 兩份表格顯示結果相同，但換行位元組不同。
    unix_bytes = b"sample,count\n0,12\n1,14\n"
    windows_bytes = b"sample,count\r\n0,12\r\n1,14\r\n"
    expected = sha256(unix_bytes).hexdigest()
    print(f"Teaching SHA-256: {expected}")
    print(f"Copy matches: {sha256(bytes(unix_bytes)).hexdigest() == expected}")
    print(f"CRLF copy matches: {sha256(windows_bytes).hexdigest() == expected}")


if __name__ == "__main__":
    demonstrate_signal_and_model()
    demonstrate_integrity()
