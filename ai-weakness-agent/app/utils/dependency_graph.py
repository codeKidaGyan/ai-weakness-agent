CONCEPT_DEPENDENCIES = {
    "Dynamic Programming": ["Recursion"],
    "Recursion": ["Functions"],
    "Integration": ["Limits", "Differentiation"],
    "Differentiation": ["Functions"],
    "Probability": ["Permutations and Combinations"],
    "Permutations and Combinations": ["Factorial"],
}


def get_prerequisites(concept_name: str) -> list[str]:
    return CONCEPT_DEPENDENCIES.get(concept_name, [])