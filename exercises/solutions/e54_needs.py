# Exercise 54 of 60: needs
# The text is a requirements file. Return package to version, only lines with ==; ignore empty lines and lines that begin with #.
# Example: needs('# mine\nopenpyxl==3.1.5\n\npandas\n') gives {'openpyxl': '3.1.5'}
# Stuck for twenty minutes? python3 try_it.py hint 54


def needs(text):
    out = {}
    for line in text.splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "==" in line:
            name, version = line.split("==")
            out[name.strip()] = version.strip()
    return out
