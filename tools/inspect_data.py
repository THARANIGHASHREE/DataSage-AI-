
def inspect_dataset(df):

    
    missing_values = df.isnull().sum().to_dict()

    
    column_types = {
        column: str(dtype)
        for column, dtype in df.dtypes.items()
    }

    
    numeric_summary = {}

    for column in df.select_dtypes(include="number").columns:

        values = df[column].dropna()

        numeric_summary[column] = {
            "minimum": float(values.min()) if not values.empty else None,
            "maximum": float(values.max()) if not values.empty else None,
            "median": float(values.median()) if not values.empty else None
        }

    
    result = {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "column_names": list(df.columns),
        "column_types": column_types,

        "missing_values": {
            column: int(count)
            for column, count in missing_values.items()
        },

        "duplicate_rows": int(df.duplicated().sum()),

        "numeric_summary": numeric_summary
    }

    return result
