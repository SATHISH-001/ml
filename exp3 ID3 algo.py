import pandas as pd
import numpy as np
from collections import Counter

# Load the dataset
file_path = "C:/Users/CSE/Desktop/ML31/id3.csv"  # ✅ Update your CSV path if needed
data = pd.read_csv(file_path)

# Print dataset info
print("Columns:", data.columns)
print("First 5 rows:\n", data.head())

# --- Helper Functions ---

def entropy(target_col):
    elements, counts = np.unique(target_col, return_counts=True)
    return np.sum([
        (-counts[i] / np.sum(counts)) * np.log2(counts[i] / np.sum(counts))
        for i in range(len(elements))
    ])

def info_gain(data, split_attribute_name, target_name="Answer"):  # ✅ Changed default to "Answer"
    total_entropy = entropy(data[target_name])
    vals, counts = np.unique(data[split_attribute_name], return_counts=True)

    weighted_entropy = np.sum([
        (counts[i] / np.sum(counts)) *
        entropy(data[data[split_attribute_name] == vals[i]][target_name])
        for i in range(len(vals))
    ])

    return total_entropy - weighted_entropy

def id3(data, original_data, features, target_attribute_name="Answer", parent_node_class=None):  # ✅ Changed default
    # If all target values have the same value, return it
    if len(np.unique(data[target_attribute_name])) <= 1:
        return np.unique(data[target_attribute_name])[0]

    # If dataset is empty, return the most common target value from original data
    elif len(data) == 0:
        return np.unique(original_data[target_attribute_name])[
            np.argmax(np.unique(original_data[target_attribute_name], return_counts=True)[1])]

    # If no features left, return parent node class
    elif len(features) == 0:
        return parent_node_class

    else:
        parent_node_class = np.unique(data[target_attribute_name])[
            np.argmax(np.unique(data[target_attribute_name], return_counts=True)[1])]

        item_values = [info_gain(data, feature, target_attribute_name) for feature in features]
        best_feature_index = np.argmax(item_values)
        best_feature = features[best_feature_index]

        tree = {best_feature: {}}
        features = [i for i in features if i != best_feature]

        for value in np.unique(data[best_feature]):
            sub_data = data[data[best_feature] == value]
            subtree = id3(sub_data, data, features, target_attribute_name, parent_node_class)
            tree[best_feature][value] = subtree

        return tree

# --- Build and print the tree ---

features = list(data.columns)
features.remove("Answer")  # ✅ Correctly removing the target column

tree = id3(data, data, features, target_attribute_name="Answer")  # ✅ Explicitly pass correct target name
# Old:
# print(tree)
def print_tree(tree, indent=""):
    if isinstance(tree, dict):
        for key, value in tree.items():
            print(indent + str(key))
            for subkey in value:
                print(indent + "  └── " + str(subkey))
                print_tree(value[subkey], indent + "      ")
    else:
        print(indent + "  → " + str(tree))

# New:
print("\n📚 Decision Tree Structure:\n")
print_tree(tree)


