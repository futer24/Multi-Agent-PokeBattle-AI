print("Testing AutoGen...")
try:
    import autogen
    print(f"AutoGen Version: {autogen.__version__}")
except Exception as e:
    print(f"AutoGen Error: {e}")
