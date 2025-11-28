import re

def parse_year(description):
    return re.search(r'(\d{4})(?=\s*г\.)', description).group()

def parse_condition_body(description):
    return re.search(r'(?:Б/у|новый)\s+([^\s,]+)', description, re.IGNORECASE).group().split()
    
def parse_engine_capacity(description):
    engine_capacity = re.search(r"(\d+(?:\.\d+)?)\s*л", description)

    if engine_capacity:
        return engine_capacity.group(1)
    return None

def parse_fuel_type(description):
    fuel_type = re.search(r"(бензин|дизель|гибрид|электричество)", description, re.IGNORECASE)
    if fuel_type:
        return fuel_type.group(1)
    else:
        return None

def parse_gearbox(description):
    gearbox = re.search(r"КПП\s+(\w+)", description, re.IGNORECASE)
    if gearbox:
        return gearbox.group(1)
    else:
        return None
    
def parse_mileage(description):
    mileage = re.search(r"(\d[\d\s]*)\s*км", description, re.IGNORECASE)
    if mileage:
        return int(mileage.group(1).replace(" ", ""))
    else:
        return None