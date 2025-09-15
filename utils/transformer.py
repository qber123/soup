import datetime

def year_to_old(X):
    current_year = datetime.date.today().year
    return current_year - X

def year_feature_names(input_features, transformer=None):
    return ["years_old"]