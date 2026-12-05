import random

DEFAULT_QUESTIONS_PAIRINGS = [
    ("Mitochondria", "The powerhouse of the cell, responsible for producing energy."), 
    ("Nucleus", "The organelle that contains the cell's genetic material."),
    ("Ribosome", "The organelle responsible for protein synthesis."),
    ("Endoplasmic Reticulum", "A network of membranes involved in protein and lipid synthesis."),
]

def parse_notes(text): 
    """Turn the text into a list of questions and answers."""
    pairs = []
    for line in text.splitlines():
        if ":" not in line:
            continue
        term, definition = line.split(":", 1)
        term = term.strip()
        definition = definition.strip()
        if term != "" and definition != "":
            pairs.append((term, definition))
    return pairs

def make_question_pairs(pairs):
    """Create a list of question and answer pairs from the provided text."""
    right_term, definition = random.choice(pairs)
    other_terms = [term for term, _ in pairs if term != right_term]
    wrong_terms = random.sample(other_terms, 3)
    choices = [right_term] + wrong_terms
    random.shuffle(choices)
    return definition, right_term, choices

if __name__ == "__main__":
    # Example usage
    notes_text = """Mitochondria: The powerhouse of the cell, responsible for producing energy.
Nucleus: The organelle that contains the cell's genetic material.
Ribosome: The organelle responsible for protein synthesis.
Endoplasmic Reticulum: A network of membranes involved in protein and lipid synthesis."""
    pairs = parse_notes(notes_text)
    print("Parsed pairs:", pairs)
    print(make_question_pairs(pairs))