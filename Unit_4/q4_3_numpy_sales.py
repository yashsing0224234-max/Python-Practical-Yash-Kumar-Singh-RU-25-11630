# Name: Yash Kumar Singh
# Roll Number: RU-25-11630
# Unit: 4
# Question: 4.3

from pathlib import Path
import numpy as np


def main():
    folder = Path(__file__).resolve().parent
    rng = np.random.default_rng(42)
    values = rng.integers(100, 1000, size=120).astype(float)
    values[5], values[46] = -1, np.nan
    raw = values.reshape(30, 4)
    invalid = ~np.isfinite(raw) | (raw < 0)

    # Ignore invalid values when finding each store's median.
    masked = np.ma.array(raw, mask=invalid)
    medians = np.ma.median(masked, axis=0).filled(np.nan)
    sales = np.where(invalid, medians, raw)
    blocks = sales.reshape(3, 10, 4)  # assignment's three 10-day blocks
    cutoff = np.percentile(sales, 90)
    outliers = sales[sales > cutoff]
    shares = 100 * sales / sales.sum(axis=1, keepdims=True)

    np.set_printoptions(precision=2, suppress=True)
    report = [
        f"Shapes: {values.shape}, {sales.shape}, {blocks.shape}",
        f"Invalid values replaced: {invalid.sum()}",
        f"Store medians: {medians}",
        f"Daily sums: {sales.sum(axis=1)}",
        f"Daily means: {sales.mean(axis=1)}",
        f"Daily standard deviations: {sales.std(axis=1)}",
        f"Daily top stores (1–4): {sales.argmax(axis=1) + 1}",
        f"Store sums: {sales.sum(axis=0)}",
        f"Store means: {sales.mean(axis=0)}",
        f"Store standard deviations: {sales.std(axis=0)}",
        f"Top day per store (1–30): {sales.argmax(axis=0) + 1}",
        f"Days 11–20, store 2: {blocks[1, :, 1]}",
        f"First week, stores 1 and 3:\n{sales[:7, [0, 2]]}",
        f"90th percentile: {cutoff:.2f}",
        f"Outliers above cutoff: {outliers}",
        f"Store shares per day (first 5 days):\n{shares[:5]}",
    ]
    output = "\n".join(report) + "\n"
    (folder / "sales_matrix_report.txt").write_text(output, encoding="utf-8")
    np.savetxt(folder / "sales_matrix.csv", sales, fmt="%.2f", delimiter=",",
               header="Store_1,Store_2,Store_3,Store_4", comments="")
    assert sales.shape == (30, 4) and blocks.shape == (3, 10, 4)
    assert invalid.sum() == 2 and np.isfinite(sales).all()
    assert np.allclose(shares.sum(axis=1), 100)
    print(output, end="")


if __name__ == "__main__":
    main()
