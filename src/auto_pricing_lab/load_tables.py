# 1. imports
from auto_pricing_lab.load_data import load
from auto_pricing_lab.database import conn

INTEGER_NUMBERS = ["IDpol", "ClaimNb", "VehPower", "VehAge", "DrivAge", "BonusMalus", "Density"]

#2. manage data
def get_clean_data(name):
    df = load(name)
    for col in INTEGER_NUMBERS:
        if col in df.columns:
            df[col] = df[col].astype(int)
    return df

def fill_table(name, table):
    df = get_clean_data(name)
    with conn.cursor() as cur:
        cur.execute(f"TRUNCATE {table}")
        with cur.copy(f"COPY {table} FROM STDIN") as copy:
            for row in df.itertuples(index=False):
                copy.write_row(row)

    conn.commit()
    print(table, "done:", len(df), "rows")

#Function calls
fill_table("sev", "claims")
fill_table("freq", "policies")   

