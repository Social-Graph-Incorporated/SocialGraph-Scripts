"""
Scrambling a list of nodes to create a different permutation of the list while keeping the same structure of the nodes.
Helps with anonymity a little bit. ...Slightly.

TODO: Find a better way to implement this for future use.
TODO: Scramble only the nodes, not their connections
"""

# Use inputs here
file_import = "/Users/phung/Downloads/social-graph-scripts/SocialGraph-Scripts/ResearchSampleData.csv" # Use the relative path to the file you want scrambled.

# ============================== Do not touch under this line ==============================
import csv
import random

file_export = "{}_Scrambled.csv".format(file_import.split(".")[0])

# Reading the file and then converting it into a useable list.
with open(file_import, "r", newline="") as f:
    reader = csv.reader(f)
    next(reader)  # skip header
    rows = list(reader)

# Rename labels randomly, keep connection structure
labels = [row[0] for row in rows]
new_labels = labels[:]
random.shuffle(new_labels)
mapping = {label: new_label for label, new_label in zip(labels, new_labels)}

# 
out_rows = []
for label, type_, neighbours in rows:
    new_label = mapping[label]
    if neighbours.strip():
        ids = [n.strip() for n in neighbours.split(",")]
        new_neighbours = ", ".join(mapping[n] for n in ids)
    else:
        new_neighbours = ""
    out_rows.append([new_label, type_, new_neighbours])

random.shuffle(out_rows)

with open(file_export, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(out_rows)

print(f"Wrote {len(out_rows)} rows to {file_export}")
print("Mapping:", mapping)