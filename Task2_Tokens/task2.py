import tiktoken
import json
encoding = tiktoken.get_encoding("o200k_base")
sentence = "Artificial intelligence helps people solve problems."
paragraph = """
Artificial intelligence is changing the modern world.
It is used in education, healthcare, banking and business.
AI systems can understand information and generate useful answers.
Machine learning helps computers learn from data.
"""
page = """
Artificial intelligence is an important technology in the modern world.
It allows computers to perform tasks that normally require human intelligence.
These tasks include understanding language, recognizing images, solving problems
and making predictions.

Machine learning is a major part of artificial intelligence.
It helps computers learn patterns from data without being explicitly programmed.
Deep learning uses neural networks to process complex information.
These technologies are used in healthcare, education, banking and transportation.

Natural Language Processing helps computers understand human language.
It is used in chatbots, translation systems and text summarization.
Large Language Models are trained using large amounts of text data.
They can answer questions, write content and generate computer programs.

Artificial intelligence is also useful in customer support.
A chatbot can answer common questions and classify customer complaints.
It can reduce manual work and provide faster responses to customers.
"""
json_text = json.dumps({
    "customer_id": 101,
    "name": "Arun",
    "issue": "Payment failed",
    "category": "Billing",
    "priority": "High",
    "status": "Open"
})
tamil_text = "வணக்கம்! செயற்கை நுண்ணறிவு தொழில்நுட்பம் மிகவும் பயனுள்ளதாக உள்ளது."
texts = {
    "Sentence": sentence,
    "Paragraph": paragraph,
    "Page": page,
    "JSON": json_text,
    "Tamil": tamil_text
}

print("=" * 60)
print("TOKEN COUNTING")
print("=" * 60)
for name, text in texts.items():
    words = len(text.split())
    tokens = len(encoding.encode(text))
    if tokens > 0:
        ratio = words / tokens
    else:
        ratio = 0
    print(f"\n{name}:")
    print(f"Words: {words}")
    print(f"Tokens: {tokens}")
    print(f"Words per token: {ratio:.2f}")
def estimate_cost(input_tokens, output_tokens, price_in, price_out):
    input_cost = (input_tokens / 1000000) * price_in
    output_cost = (output_tokens / 1000000) * price_out
    total_cost = input_cost + output_cost
    return total_cost
print("\n" + "=" * 60)
print("MONTHLY BOT COST ESTIMATION")
print("=" * 60)
price_in = 0.10
price_out = 0.50
chats_per_day = 1000
input_per_chat = 1500
output_per_chat = 400
daily_input_tokens = chats_per_day * input_per_chat
daily_output_tokens = chats_per_day * output_per_chat
monthly_input_tokens = daily_input_tokens * 30
monthly_output_tokens = daily_output_tokens * 30
monthly_cost = estimate_cost(
    monthly_input_tokens,
    monthly_output_tokens,
    price_in,
    price_out
)
print(f"Chats per day: {chats_per_day}")
print(f"Daily input tokens: {daily_input_tokens}")
print(f"Daily output tokens: {daily_output_tokens}")
print(f"Monthly input tokens: {monthly_input_tokens}")
print(f"Monthly output tokens: {monthly_output_tokens}")
print(f"Estimated monthly cost: ${monthly_cost:.2f}")
print("\n" + "=" * 60)
print("CONTEXT WINDOW CHECK")
print("=" * 60)
for name, text in texts.items():
    token_count = len(encoding.encode(text))
    if token_count <= 8192:
        result_8k = "Fits"
    else:
        result_8k = "Does not fit"

    if token_count <= 128000:
        result_128k = "Fits"
    else:
        result_128k = "Does not fit"

    print(f"\n{name}: {token_count} tokens")
    print(f"8K Context: {result_8k}")
    print(f"128K Context: {result_128k}")
print("\nTOKEN COUNT SUMMARY")
print("=" * 60)
for name, text in texts.items():
    words = len(text.split())
    tokens = len(encoding.encode(text))
    print(f"{name}: {words} words -> {tokens} tokens")
print("\nMONTHLY COST")
print(f"Estimated monthly cost: ${monthly_cost:.2f}")
print("\nCONTEXT WINDOW CHECK")
for name, text in texts.items():
    tokens = len(encoding.encode(text))
    result_8k = "Fits" if tokens <= 8192 else "Does not fit"
    result_128k = "Fits" if tokens <= 128000 else "Does not fit"
    print(f"{name}: 8K - {result_8k} | 128K - {result_128k}")