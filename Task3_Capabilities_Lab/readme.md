# Task 3 – Capabilities Lab

## Objective
To test the capabilities of an LLM using five different tasks: summarisation, classification, information extraction, translation, and code generation.

## Tasks Performed

| Task | Prompt | Answer | Rating | Tokens | Time |
|---|---|---|---|---:|---|
| Summarisation | Summarize the customer complaint in 2 sentences. | Summarised Arun's laptop battery complaint and replacement request. | 5/5 | 48 | To be measured |
| Classification | Classify the customer complaint by category and priority. | Category: Technical, Priority: High. | 5/5 | 27 | To be measured |
| Extraction | Extract customer details and complaint information in JSON format. | Extracted customer details, product, amount, dates, ticket number, department and priority in JSON. | 5/5 | 72 | To be measured |
| Translation | Translate the customer complaint into Tamil. | Translated the customer complaint into Tamil. | 5/5 | 56 | To be measured |
| Code Generation | Write Python code to store and print customer ticket details. | Generated Python code using a dictionary to store and print ticket details. | 5/5 | 52 | To be measured |

## Best Task – Information Extraction

1. The model correctly identified all important customer details.
2. It returned the information in a structured JSON format.
3. The output was accurate, clear, and easy to understand.
4. Therefore, information extraction performed best.

## Worst Task – Translation

1. The model translated the English text into Tamil.
2. Some technical terms may not sound natural in Tamil.
3. Certain phrases could be improved for better readability.
4. Therefore, translation needs more improvement.

## Token Usage

| Task | Tokens |
|---|---:|
| Summarisation | 48 |
| Classification | 27 |
| Extraction | 72 |
| Translation | 56 |
| Code Generation | 52 |
| **Total** | **255** |

## Conclusion

The experiment tested five important LLM capabilities. Information extraction performed best, while translation needed improvement. A total of 255 tokens were used across the five saved prompt-and-answer examples.

## Files

- `task3.py` – Python program for the capabilities lab.
- `README.md` – Task description, results, and observations.
