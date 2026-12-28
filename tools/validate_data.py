
def validate_dataset(original_df, cleaned_df):

    result = {

        "rows_before": len(original_df),

        "rows_after": len(cleaned_df),

        "columns_before": len(original_df.columns),

        "columns_after": len(cleaned_df.columns),

        "duplicates_before": int(
            original_df.duplicated().sum()
        ),

        "duplicates_after": int(
            cleaned_df.duplicated().sum()
        ),

        "missing_before": {
            column: int(count)
            for column, count in
            original_df.isnull().sum().items()
        },

        "missing_after": {
            column: int(count)
            for column, count in
            cleaned_df.isnull().sum().items()
        }

    }

    return result
