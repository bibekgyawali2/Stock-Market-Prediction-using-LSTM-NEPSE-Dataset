import kagglehub
import os
import shutil

print("Downloading NEPSE dataset...")

# Download latest version
path = kagglehub.dataset_download("dinkarregmi/nepse-dataset")

print("Path to dataset files:", path)

# Copy files to local directory for easier access in notebook
destination = os.path.join(os.getcwd(), "data")
if not os.path.exists(destination):
    os.makedirs(destination)

print(f"Copying files from {path} to {destination}...")

# There are many files, let's copy a few important ones or all of them into a 'data' folder
# The user wants to predict stock market, likely for a specific company or the index.
# Let's copy 'NEPSE.csv' if it exists, or just copy everything to 'data' folder.
# Based on the ls output, there are many CSVs for individual companies.
# Let's look for a file named 'NEPSE.csv' or similar for the index, or just pick a major bank like 'NABIL.csv' for demo.

# Let's copy everything to 'data' folder so the notebook can pick one.
for root, dirs, files in os.walk(path):
    for file in files:
        if file.endswith(".csv"):
             s = os.path.join(root, file)
             d = os.path.join(destination, file)
             shutil.copy2(s, d)

print(f"All CSV files copied to {destination}")
