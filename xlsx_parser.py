import pandas as pd

def parse_xlsx(filename : str):

    df = pd.read_excel("budget.xlsx")  

    # Converting to a python dict
    return df.to_dict(orient = "records")

if __name__ == "__main__":
    print(parse_xlsx("budget.xlsx"))