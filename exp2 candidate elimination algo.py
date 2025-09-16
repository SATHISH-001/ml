# import numpy as np
# import pandas as pd
# data=pd.DataFrame(data=pd.read-csv)
def is_more_general(h1, h2):
    """Check if hypothesis h1 is more general than h2"""
    for x, y in zip(h1, h2):
        if x != '?' and (x != y):
            return False
    return True

def min_generalizations(h, x):
    """Return the minimal generalizations of hypothesis h to include example x"""
    new_h = list(h)
    for i in range(len(h)):
        if h[i] == '0':
            new_h[i] = x[i]
        elif h[i] != x[i]:
            new_h[i] = '?'
    return [new_h]

def min_specializations(h, domains, x):
    """Return the minimal specializations of hypothesis h to exclude negative example x"""
    results = []
    for i in range(len(h)): 
        if h[i] == '?':
            for val in domains[i]:
                if val != x[i]:
                    new_h = list(h)
                    new_h[i] = val
                    results.append(new_h)
        elif h[i] != '0':
            # No need to specialize attribute if it's already specific and different from x[i]
            pass
    return results

def candidate_elimination(examples, domains):
    """
    examples: list of training examples (list of attribute values + class label)
    domains: list of lists containing possible values for each attribute
    """
    num_attributes = len(examples[0]) - 1

    # Initialize S and G
    S = [['0'] * num_attributes]  # most specific hypothesis
    G = [['?'] * num_attributes]  # most general hypothesis

    for x in examples:
        instance, label = x[:-1], x[-1].lower()
        if label == 'yes':
            # Remove hypotheses from G inconsistent with x
            G = [g for g in G if is_more_general(g, instance)]
            # For each hypothesis s in S, if s is not consistent with x, remove s
            S_temp = []
            for s in S:
                if all(s[i] == instance[i] or s[i] == '?' for i in range(num_attributes)):
                    S_temp.append(s)
                else:
                    # minimal generalization of s to include x
                    generalized = min_generalizations(s, instance)
                    # Keep only generalizations that are more specific than some hypothesis in G
                    for g in G:
                        for gen in generalized:
                            if is_more_general(g, gen):
                                S_temp.append(gen)
            S = S_temp

            # Remove hypotheses from S that are more general than others
            S = remove_more_general(S)
            
        else:  # label == 'no'
            # Remove hypotheses from S inconsistent with x
            S = [s for s in S if not all(s[i] == instance[i] or s[i] == '?' for i in range(num_attributes))]
            # For each hypothesis g in G, if g is consistent with x, replace g with minimal specializations
            G_temp = []
            for g in G:
                if is_more_general(g, instance):
                    specializations = min_specializations(g, domains, instance)
                    # Keep only specializations that are more general than some hypothesis in S
                    for spec in specializations:
                        for s in S:
                            if is_more_general(spec, s):
                                G_temp.append(spec)
                else:
                    G_temp.append(g)
            G = G_temp

            # Remove hypotheses from G that are less general than others
            G = remove_more_specific(G)

    return S, G

def remove_more_general(hypotheses):
    result = []
    for h in hypotheses:
        if not any(is_more_general(other, h) for other in hypotheses if other != h):
            result.append(h)
    return result

def remove_more_specific(hypotheses):
    result = []
    for h in hypotheses:
        if not any(is_more_general(h, other) for other in hypotheses if other != h):
            result.append(h)
    return result


# Example usage:     
if __name__ == "__main__":
    # Dataset: attributes + label (yes/no)
    data = [
        ['Sunny', 'Warm', 'Normal', 'Strong', 'Warm', 'Same', 'Yes'],
        ['Sunny', 'Warm', 'High', 'Strong', 'Warm', 'Same', 'Yes'],
        ['Rainy', 'Cold', 'High', 'Strong', 'Warm', 'Change', 'No'],
        ['Sunny', 'Warm', 'High', 'Strong', 'Cool', 'Change', 'Yes'],
    ]

    # Domains of each attribute (possible values)
    domains = [
        ['Sunny', 'Rainy', 'Cloudy'],
        ['Warm', 'Cold'],
        ['Normal', 'High'],
        ['Strong', 'Weak'],
        ['Warm', 'Cool'],
        ['Same', 'Change'],
    ]

    S_final, G_final = candidate_elimination(data, domains)

    print("Final Specific boundary (S):")
    for s in S_final:
        print(s)
    print("\nFinal General boundary (G):")
    for g in G_final:
        print(g)
 