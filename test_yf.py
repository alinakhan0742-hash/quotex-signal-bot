import yfinance as yf
import pandas as pd

print("yfinance version:", yf.__version__)

# Test with auto_adjust=False (new param)
df = yf.download('EURUSD=X', period='5d', interval='5m', progress=False, auto_adjust=False)
print("\nType:", type(df))
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print(df.head())

# If it's a tuple, unpack
if isinstance(df, tuple):
    print("\nIt's a tuple! Length:", len(df))
    for i, item in enumerate(df):
        print(f"  Item {i}: type={type(item)}, shape={item.shape if hasattr(item, 'shape') else 'N/A'}")
    df = df[0] if len(df) > 0 else pd.DataFrame()

print("\n--- After fix ---")
print("Type:", type(df))
if hasattr(df, 'columns'):
    print("Columns:", df.columns.tolist())
    df.columns = [c.lower() for c in df.columns]
    print("Lower columns:", df.columns.tolist())
    print(df[['open', 'high', 'low', 'close', 'volume']].head())