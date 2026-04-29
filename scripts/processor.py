import polars as pl
from scripts.loader import load_weather_dataset_from_kaggle

class DataProcessor:
    def __init__(self):
        try:
            load_weather_dataset_from_kaggle()
        except:
            print("Failed to get updated dataset, skipping download.")

        self._dataset = pl.read_csv("datasets/GlobalWeatherRepository.csv")

    def process_data(self):
        # remove nans and nulls
        self._dataset = self._dataset.drop_nans().drop_nulls()
        
        # treat datetime columns
        self._dataset = self._dataset.with_columns(
            pl.col("last_updated").str.strptime(pl.Datetime, strict=False).cast(pl.Datetime),
        )

    @property
    def dataset(self):
        return self._dataset