def load_weather_dataset_from_kaggle():
    import kaggle
    from dotenv import load_dotenv

    if load_dotenv(): # Load environment variables from .env file
        kaggle.api.authenticate()

        kaggle.api.dataset_download_file(
            "nelgiriyewithana/global-weather-repository",
            file_name="GlobalWeatherRepository.csv",
            path="../datasets",
            force=True,
        )
    else:
        print("""
        Error: .env file not found or failed to load.
        Please ensure it exists and contains the KAGGLE_USERNAME and KAGGLE_API_TOKEN variables.
        """)

if __name__ == "__main__":
    load_weather_dataset_from_kaggle()