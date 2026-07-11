from dataclasses import dataclass
import pandas as pd

@dataclass
class LJData:
    dates: pd.Series
    values: pd.Series
    mean: float
    sd: float