import pandas as pd

class DefectService:

    def __init__(self):
        self.df = pd.read_csv(
            "data/manufacturing_defects_sample.csv"
        )

    def get_defect_codes(self):
        return sorted(
            self.df["defect_code"].unique().tolist()
        )

    def get_defect_details(self, defect_code):

        result = self.df[
            self.df["defect_code"] == defect_code
        ]

        if len(result) == 0:
            return None

        return result.iloc[0].to_dict()