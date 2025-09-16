import pandas as pd

# Load dataset (no header in your file)
file_path = r"C:\Users\CSE\Desktop\ML31\ws.csv"
data = pd.read_csv(file_path, header=None)

# Assign column names (based on your data)
data.columns = ["Outlook", "Temperature", "Humidity", "Wind", "Water", "Forecast", "Play"]

def candidate_elimination(data):
    X = data.iloc[:, :-1].values  # features
    y = data.iloc[:, -1].values   # target
    
    # Initialize S and G
    S = list(X[0])                # most specific hypothesis (start from first positive example)
    G = [["?" for _ in range(len(S))]]  # most general hypothesis
    
    for i, instance in enumerate(X):
        if y[i] == "Yes":
            # Positive example: generalize S if needed
            for j in range(len(S)):
                if S[j] != instance[j]:
                    S[j] = '?'
            
            # Remove from G any hypothesis inconsistent with instance
            G = [g for g in G if all(g[j] == '?' or g[j] == instance[j] for j in range(len(g)))]
            
        else:
            # Negative example: specialize G to exclude instance
            G_new = []
            for g in G:
                for j in range(len(g)):
                    if g[j] == '?':
                        if S[j] != instance[j]:
                            new_hypothesis = g.copy()
                            new_hypothesis[j] = S[j]
                            G_new.append(new_hypothesis)
                    elif g[j] != instance[j]:
                        G_new.append(g)
            G = G_new
            
            # Remove hypotheses in G that are inconsistent with S
            G = [g for g in G if any(g[j] == '?' or g[j] == S[j] for j in range(len(S)))]
    
    return S, G

S_final, G_final = candidate_elimination(data)

print("Final Specific Hypothesis S:", S_final)
print("Final General Hypotheses G:", G_final)
