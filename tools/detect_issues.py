
def detect_issues(df):

    issues = []

    
    for column, count in df.isnull().sum().items():

        if count > 0:

            issues.append(
                f"{column} contains {count} missing values"
            )

    
    duplicate_count = df.duplicated().sum()

    if duplicate_count > 0:

        issues.append(
            f"{duplicate_count} duplicate rows found"
        )

    
    for column in df.select_dtypes(include="number").columns:

        values = df[column].dropna()

        if len(values) >= 4:

            q1 = values.quantile(0.25)
            q3 = values.quantile(0.75)

            iqr = q3 - q1

            lower = q1 - 1.5 * iqr
            upper = q3 + 1.5 * iqr

            outliers = values[
                (values < lower) | (values > upper)
            ]

            if len(outliers) > 0:

                issues.append(
                    f"{column} contains {len(outliers)} possible outliers"
                )

    
    for column in df.select_dtypes(
        include=["object", "string"]
    ).columns:

        values = df[column].dropna().astype(str)

        
        if values.apply(
            lambda x: x != x.strip()
        ).any():

            issues.append(
                f"{column} contains extra spaces"
            )

        
        if values.apply(
            lambda x: x != x.title()
        ).any():

            issues.append(
                f"{column} contains inconsistent capitalization"
            )

    
    if not issues:

        issues.append(
            "No common data quality issues found"
        )

    return issues
