"""Reports using Pandas and NumPy."""
from pathlib import Path

import numpy as np
import pandas as pd

from .models import SUBJECTS

PASS_MARK = 35


def build_report(students):
    """One row per student, ranked by average."""
    if not students:
        return pd.DataFrame()
    df = pd.DataFrame(
        [{"roll_no": s.roll_no, "name": s.name, **s.marks} for s in students.values()]
    )
    scores = df[list(SUBJECTS)].to_numpy()
    df["average"] = np.round(scores.mean(axis=1), 2)
    df["result"] = np.where(scores.min(axis=1) >= PASS_MARK, "Pass", "Fail")
    df["rank"] = df["average"].rank(ascending=False, method="min").astype(int)
    return df.sort_values(["rank", "roll_no"]).reset_index(drop=True)


def subject_stats(report):
    return report[list(SUBJECTS)].agg(["mean", "max", "min", "std"]).round(2).fillna(0)


def export_csv(report, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    report.to_csv(path, index=False)
    return path
