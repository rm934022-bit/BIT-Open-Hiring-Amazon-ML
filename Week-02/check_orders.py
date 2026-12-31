import pandas as pd


def check():
    df=pd.read_csv("orders_clean.csv")
    review=pd.read_csv("orders_review.csv")
    assert set(df.order_id)=={f"T{i:02}" for i in range(1,25)}
    assert set(review.order_id)=={"T25","T26","T27","T28"}
    assert len(review)==4 and df.order_id.is_unique
    assert df.isna().sum().sum()==0
    assert set(df["size"])=={"S","M","L","XL"}
    assert set(df.city)=={"Tiruppur","Coimbatore","Erode","Salem","Unknown"}
    assert df.loc[df.order_id=="T09","city"].item()=="Unknown"
    assert (df.units>0).all() and (df.units%1==0).all()
    assert (df.unit_price>0).all()
    assert (df.total_inr==(df.units*df.unit_price).round(2)).all()
    assert df.units.sum()==380 and df.total_inr.sum()==71520
    print("PASS - IDs, missing values, cities, sizes, units and totals")
    print(df.head(4).to_string(index=False))
    print("Total units:",df.units.sum())
    print("Order value (INR):",df.total_inr.sum())


if __name__=="__main__":
    check()
