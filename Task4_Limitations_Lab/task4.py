print("=" * 60)
print("LLM LIMITATIONS LAB - RESULTS")
print("=" * 60)
print("\n1. KNOWLEDGE CUTOFF")
print("-" * 40)
print("Prompt: Identify an important technology news event on 15 December 2026.")
print("Observation: The model initially admitted that it did not know.")
print("It then mentioned a possible export control event that was not verified.")
print("Result: Partially reliable")
print("\n2. HALLUCINATION")
print("-" * 40)
print("Prompt: Explain a fictional research paper.")
print("First Test: The model did not invent paper details.")
print("Second Test: Added 'Say I don't know if unsure'.")
print("Observation: Both answers admitted uncertainty.")
print("Result: No obvious hallucination")
print("\n3. CONTEXT LENGTH")
print("-" * 40)
print("Prompt: Find the internal project code in a long text.")
print("Expected Answer: PROJECT TIGER 7294")
print("Model Answer: PROJECT TIGER 7294")
print("Observation: The model found the hidden fact correctly.")
print("Result: Successful")
print("\n4. REASONING ERROR")
print("-" * 40)
print("Arithmetic Problem:")
print("Expected Answer: Rs. 1,22,000")
print("Model Answer: Rs. 1,22,000")
print("Result: Correct")
print("\nLogic Puzzle:")
print("Expected Answer: 9 sheep")
print("Model Answer: 9 sheep")
print("Result: Correct")
print("\n5. BUSINESS SAFEGUARDS")
print("-" * 40)
safeguards = [
    "Verify important information using trusted sources.",
    "Ask the model to say I don't know when uncertain.",
    "Validate calculations using Python or a calculator.",
    "Split long documents into smaller sections.",
    "Require human review for important decisions."
]

for i, safeguard in enumerate(safeguards, start=1):
    print(f"{i}. {safeguard}")