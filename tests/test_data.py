from src.analysis import load_data, SNAPSHOT

def test_purchases_valid():
    df=load_data()
    assert df.customer_id.nunique()==220
    assert df.order_id.is_unique and (df.order_date<SNAPSHOT).all()
