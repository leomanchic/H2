"""Выполняет код solution.ipynb по порядку в одном пространстве имён."""
import argparse
import os
from pathlib import Path
import nbformat

os.environ["MPLBACKEND"] = "Agg"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "3"
import matplotlib.pyplot as plt

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--predict-only', action='store_true',
                        help='Обучить V2, V3 и V4 с готовыми параметрами без кросс-валидации')
    args = parser.parse_args()
    path = Path(__file__).with_name("solution.ipynb")
    nb = nbformat.read(path, as_version=4)
    nbformat.validate(nb)
    state = {"__name__": "__main__"}
    for i, cell in enumerate(nb.cells, 1):
        if args.predict_only and 'predict' not in cell.metadata.get('tags', []):
            continue
        if cell.cell_type == "code":
            print(f"Ячейка {i} из {len(nb.cells)}", flush=True)
            exec(compile(cell.source, f"{path.name} / {i}", "exec"), state)
            plt.close("all")
    print('Готово. Сохранены версии V2–V4. Файл submission.csv соответствует V4.')
