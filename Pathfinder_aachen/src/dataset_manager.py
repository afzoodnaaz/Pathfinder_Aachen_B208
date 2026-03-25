import pandas as pd


class DatasetManager:
    def __init__(self):
        self.locations = None
        self.hospitals = None
        self.cases = None

    def load_data(self):
        self.locations = pd.read_csv("data/locations.csv")
        self.hospitals = pd.read_csv("data/hospitals.csv")
        self.cases = pd.read_csv("data/cases.csv")

    def get_locations(self):
        return self.locations

    def get_hospitals(self):
        return self.hospitals

    def get_cases(self):
        return self.cases