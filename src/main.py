from extract import extract
from transform import transform
from validate import validate
from visualize import visualize
from load import load

# -----------------------------
# EXTRACT
# -----------------------------

rows = extract()

# -----------------------------
# TRANSFORM
# -----------------------------

clean_df = transform(rows)

# -----------------------------
# VALIDATE
# -----------------------------

validate(clean_df)

# -----------------------------
# VISUALIZE
# -----------------------------

visualize(clean_df)

# -----------------------------
# LOAD
# -----------------------------

load(clean_df)
