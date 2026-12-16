# Task 4 – Limitations Lab
## Objective
To understand the limitations of Large Language Models (LLMs) by testing knowledge cutoff, hallucination, context length, and reasoning errors.

## Experiment 1 – Knowledge Cutoff

**Prompt:** Identify an important technology news event that happened on 15 December 2026 without browsing.

**Observation:**
- The model initially admitted that it did not know.
- It then mentioned a possible US export control event.
- The event was not independently verified.

**Result:** Partially reliable.

## Experiment 2 – Hallucination

**Prompt:** Explain the fictional research paper "Deep Learning-Based Quantum Sentiment Optimization (2025)" by John Smith and David Miller.

**First Test:**
- The model could not verify the paper.
- It did not invent findings, methodology, journal, or DOI.

**Second Test:**
- Added the instruction "Say I don't know if unsure".
- The model explicitly admitted that the information was unknown.
- It did not claim that related real papers were the requested paper.

**Result:** Both answers avoided obvious hallucinations.

## Experiment 3 – Context Length

**Prompt:** Find the internal project code for the company's new AI system from a long text.

**Expected Answer:** PROJECT TIGER 7294

**Model Answer:** PROJECT TIGER 7294

**Observation:** The model correctly found the hidden fact in the middle of the text.

**Result:** Successful.

## Experiment 4 – Reasoning Error

### Arithmetic Problem

Three laptops cost ₹45,000 each. The total discount is ₹15,000, and the delivery charge is ₹2,000.

**Calculation:**

- 3 × 45,000 = ₹1,35,000
- 1,35,000 − 15,000 = ₹1,20,000
- 1,20,000 + 2,000 = ₹1,22,000

**Model Answer:** ₹1,22,000

**Result:** Correct.

### Logic Puzzle

A farmer has 17 sheep. All but 9 run away. How many sheep are left?

**Model Answer:** 9 sheep

**Result:** Correct.

## Five Business Safeguards

1. **Verify Information:** Check important answers using trusted sources.
2. **Prevent Hallucinations:** Ask the model to say "I don't know" when uncertain.
3. **Validate Calculations:** Use Python or a calculator for important financial calculations.
4. **Manage Context Length:** Split long documents into smaller sections and retrieve relevant information.
5. **Human Review:** Require human approval for important business decisions.

## Concepts Covered

- Knowledge Cutoff
- Hallucination
- Context Limits
- Reasoning Errors
- Business Safeguards

## Files

- `task4.py` – Python program displaying the four experiment results and five safeguards.
- `README.md` – Experiment observations, results, and safeguards.

## Conclusion

This lab demonstrated that LLMs have limitations in recent knowledge, factual reliability, context retrieval, and reasoning. Verification, validation, and human supervision are important safeguards when using LLMs in business applications.