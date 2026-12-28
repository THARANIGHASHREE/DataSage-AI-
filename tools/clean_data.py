
def clean_dataset(df, approved_actions):

    cleaned_df = df.copy()
    action_log = []

    for action in approved_actions:

        
        if action == "remove_duplicates":

            before = len(cleaned_df)
            cleaned_df = cleaned_df.drop_duplicates()
            removed = before - len(cleaned_df)

            action_log.append(
                f"Removed {removed} duplicate rows"
            )

        
        elif action == "fill_missing_numeric":

            columns = cleaned_df.select_dtypes(
                include="number"
            ).columns

            for column in columns:

                if cleaned_df[column].isnull().sum() > 0:

                    median_value = cleaned_df[column].median()

                    cleaned_df[column] = cleaned_df[column].fillna(
                        median_value
                    )

                    action_log.append(
                        f"Filled missing values in {column} "
                        f"using median {median_value}"
                    )

        
        elif action == "fill_missing_text":

            columns = cleaned_df.select_dtypes(
                include=["object", "string"]
            ).columns

            for column in columns:

                if cleaned_df[column].isnull().sum() > 0:

                    mode_values = cleaned_df[column].mode(
                        dropna=True
                    )

                    fill_value = (
                        mode_values.iloc[0]
                        if not mode_values.empty
                        else "Unknown"
                    )

                    cleaned_df[column] = cleaned_df[column].fillna(
                        fill_value
                    )

                    action_log.append(
                        f"Filled missing values in {column} "
                        f"using {fill_value}"
                    )

        
        elif action == "standardize_text":

            columns = cleaned_df.select_dtypes(
                include=["object", "string"]
            ).columns

            for column in columns:

                cleaned_df[column] = cleaned_df[column].apply(
                    lambda value: value.strip().title()
                    if isinstance(value, str)
                    else value
                )

            action_log.append(
                "Standardized text columns"
            )

    if not action_log:
        action_log.append(
            "No cleaning operations were performed"
        )

    return cleaned_df, action_log
