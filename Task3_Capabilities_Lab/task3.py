import tiktoken
import time
encoding = tiktoken.get_encoding("o200k_base")
experiments = [
    {
        "task": "Summarisation",
        "prompt": "Summarize the customer complaint in 2 sentences.",
        "answer": "Arun purchased a laptop for Rs. 55,000, but its battery was not working. He requested a replacement and the technical team assigned high-priority ticket 1025.",
        "rating": 5,
        "improvement": "Make the summary shorter."
    },
    {
        "task": "Classification",
        "prompt": "Classify the complaint into category and priority.",
        "answer": "Category: Technical\nPriority: High\nReason: The laptop battery is not working properly.",
        "rating": 5,
        "improvement": "Include a confidence score."
    },
    {
        "task": "Extraction",
        "prompt": "Extract customer details and present them in JSON format.",
        "answer": '{"customer_name":"Arun","company":"ABC Electronics","product":"Laptop","amount":"Rs. 55,000","purchase_date":"10 December 2026","complaint_date":"12 December 2026","ticket_number":1025,"department":"Technical","priority":"High","solution":"Replacement"}',
        "rating": 5,
        "improvement": "Use standard date and numeric formats."
    },
    {
        "task": "Translation",
        "prompt": "Translate the customer complaint into Tamil.",
        "answer": "ABC Electronics ஒரு ஆன்லைன் ஷாப்பிங் நிறுவனம். வாடிக்கையாளர் Arun மடிக்கணினியை வாங்கினார். அதன் பேட்டரி சரியாக வேலை செய்யவில்லை. அவர் மாற்றுப் பொருளைக் கோரினார்.",
        "rating": 5,
        "improvement": "Improve natural Tamil wording."
    },
    {
        "task": "Code Generation",
        "prompt": "Write Python code to store customer details in a dictionary and print them.",
        "answer": 'customer = {"name": "Arun", "product": "Laptop", "category": "Technical", "priority": "High", "ticket_number": 1025}\nprint(customer)',
        "rating": 5,
        "improvement": "Add input validation."
    }
]
print("=" * 90)
print("CAPABILITIES LAB - RESULTS")
print("=" * 90)
for item in experiments:

    prompt_tokens = len(encoding.encode(item["prompt"]))
    answer_tokens = len(encoding.encode(item["answer"]))

    total_tokens = prompt_tokens + answer_tokens

    print("\nTask:", item["task"])
    print("Prompt:", item["prompt"])
    print("Answer:", item["answer"])
    print("Rating:", str(item["rating"]) + "/5")
    print("Tokens:", total_tokens)
    print("Prompt Tokens:", prompt_tokens)
    print("Answer Tokens:", answer_tokens)
    print("Improvement:", item["improvement"])

print("\n" + "=" * 90)
print("BEST AND WORST TASK")
print("=" * 90)
print("Best Task: Extraction")
print("Reason: The model correctly extracted customer details in JSON format.")
print("\nWorst Task: Translation")
print("Reason: Technical words may require improvement to sound natural in Tamil.")