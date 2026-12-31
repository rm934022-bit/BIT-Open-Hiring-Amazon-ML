import pandas as pd

sizes={"SMALL":"S","MEDIUM":"M","LARGE":"L"}
allowed=("S","M","L","XL")


def inspect(raw):
    print("Rows and columns:",raw.shape)
    print(raw.dtypes.to_string())
    print("Repeated order IDs:",raw.order_id.duplicated().sum())
    print("Missing city:",raw.city.isna().sum())
    print("Missing units:",raw.units.isna().sum())
    print("Raw size labels:",len(list(raw["size"].unique())))


def clean(raw):
    df=raw.copy()
    df["city"]=df.city.str.strip().str.title().replace({"Tirupur":"Tiruppur","":"Unknown"}).fillna("Unknown")
    df["size"]=df["size"].str.strip().str.upper().replace(sizes)
    df["units"]=pd.to_numeric(df.units,errors="coerce")
    df["unit_price"]=pd.to_numeric(df.unit_price,errors="coerce")

    df=df.drop_duplicates()
    if df.order_id.duplicated().any():
        raise ValueError("Check different orders with the same ID")

    valid=(df.units>0)&(df.units%1==0)&(df.unit_price>0)&df["size"].isin(allowed)
    review=raw.loc[df.index[~valid]].copy()
    kept=df.loc[valid].copy()
    kept["units"]=kept.units.astype(int)
    kept["total_inr"]=(kept.units*kept.unit_price).round(2)
    print("Input rows:",len(raw))
    print("Duplicates removed:",len(raw)-len(df))
    print("Orders kept:",len(kept))
    print("Orders needing review:",len(review))
    print(review.to_string(index=False))
    return kept,review


def save(kept,review):
    kept.to_csv("orders_clean.csv",index=False)
    review.to_csv("orders_review.csv",index=False)
    print("Saved orders_clean.csv and orders_review.csv")


if __name__=="__main__":
    import sys
    raw=pd.read_csv("orders_raw.csv")
    if "--inspect" in sys.argv:
        inspect(raw)
    else:
        kept,review=clean(raw)
        save(kept,review)
