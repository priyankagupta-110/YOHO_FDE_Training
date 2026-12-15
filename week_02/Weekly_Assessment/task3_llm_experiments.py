import os
import tiktoken
from openai import OpenAI
from dotenv import load_dotenv

# ==============================================================================
# SETUP: Load GROQ_API_KEY from .env and connect to Groq's OpenAI-compatible API
# ==============================================================================
load_dotenv()

GROQ_BASE_URL = "".join(["https://", "api.", "groq", ".com", "/openai/v1"])

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url=GROQ_BASE_URL
)

# Filter strictly for standard text-chat models (llama, qwen, gemma)
available_models = [m.id for m in client.models.list().data]
text_chat_models = [
    m for m in available_models
    if any(k in m.lower() for k in ["llama", "qwen", "gemma"])
    and "guard" not in m.lower()
]

# Prefer llama-3.3-70b-versatile if present, otherwise use the first available text chat model
MODEL_NAME = (
    "llama-3.3-70b-versatile"
    if "llama-3.3-70b-versatile" in text_chat_models
    else text_chat_models[0]
)
print(f"Using Groq model: {MODEL_NAME}\n")

# ==============================================================================
# 1. COUNT TOKENS FOR 4 TEXTS WITH TIKTOKEN & CALCULATE WORDS PER TOKEN
# ==============================================================================
encoding = tiktoken.get_encoding("cl100k_base")

texts = [
    "Hello world!",
    "Artificial intelligence is transforming enterprise customer support.",
    "Antidisestablishmentarianism is a famously long English word.",
    "def calculate_gst(amount): return round(amount * 0.18, 2)"
]

print("=" * 95)
print("1. TOKEN COUNT & WORDS PER TOKEN TABLE")
print("=" * 95)
print(f"| {'Text':<58} | {'Words':<5} | {'Tokens':<6} | {'Words/Token':<11} |")
print(f"|{'-'*60}|{'-'*7}|{'-'*8}|{'-'*13}|")

for t in texts:
    word_count = len(t.split())
    token_count = len(encoding.encode(t))
    words_per_token = word_count / token_count
    print(f"| {t:<58} | {word_count:<5} | {token_count:<6} | {words_per_token:<11.2f} |")

# ==============================================================================
# 2. ESTIMATE MONTHLY COST (300 CHATS/DAY, 1200 INPUT + 300 OUTPUT TOKENS)
# ==============================================================================
INPUT_PRICE_PER_1M = 0.15   # $0.15 per 1M input tokens
OUTPUT_PRICE_PER_1M = 0.60  # $0.60 per 1M output tokens

chats_per_day = 300
days_per_month = 30
total_chats = chats_per_day * days_per_month

total_input_tokens = total_chats * 1200
total_output_tokens = total_chats * 300

monthly_input_cost = (total_input_tokens / 1_000_000) * INPUT_PRICE_PER_1M
monthly_output_cost = (total_output_tokens / 1_000_000) * OUTPUT_PRICE_PER_1M
total_monthly_cost = monthly_input_cost + monthly_output_cost

print("\n" + "=" * 95)
print("2. MONTHLY COST ESTIMATE TABLE")
print("=" * 95)
print(f"| {'Metric':<35} | {'Value':<30} |")
print(f"|{'-'*37}|{'-'*32}|")
print(f"| {'Daily Chats':<35} | {chats_per_day:<30,} |")
print(f"| {'Monthly Chats (30 days)':<35} | {total_chats:<30,} |")
print(f"| {'Monthly Input Tokens (1,200/chat)':<35} | {total_input_tokens:<30,} |")
print(f"| {'Monthly Output Tokens (300/chat)':<35} | {total_output_tokens:<30,} |")
print(f"| {'Input Cost ($0.15 / 1M tokens)':<35} | ${monthly_input_cost:<29.2f} |")
print(f"| {'Output Cost ($0.60 / 1M tokens)':<35} | ${monthly_output_cost:<29.2f} |")
print(f"| {'Total Estimated Monthly Cost':<35} | ${total_monthly_cost:<29.2f} |")

# ==============================================================================
# 3. RUN ONE PROMPT 5 TIMES AT TEMPERATURE 0 AND 1.0
# ==============================================================================
prompt_temp = "Write a single short slogan for a tech startup. Reply with only the slogan."

print("\n" + "=" * 95)
print("3. TEMPERATURE VARIATION TABLE (5 RUNS EACH)")
print("=" * 95)
print(f"| {'Run':<5} | {'Temperature = 0.0 (Deterministic)':<42} | {'Temperature = 1.0 (Creative/Varied)':<42} |")
print(f"|{'-'*7}|{'-'*44}|{'-'*44}|")

temp0_outputs = []
temp1_outputs = []

for i in range(5):
    res0 = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt_temp}],
        temperature=0.0,
        max_tokens=100
    )
    temp0_outputs.append((res0.choices[0].message.content or "").strip().replace("\n", " "))

    res1 = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt_temp}],
        temperature=1.0,
        max_tokens=100
    )
    temp1_outputs.append((res1.choices[0].message.content or "").strip().replace("\n", " "))

for i in range(5):
    print(f"| {i+1:<5} | {temp0_outputs[i][:42]:<42} | {temp1_outputs[i][:42]:<42} |")

# ==============================================================================
# 4. HALLUCINATION TEST (MADE-UP FACT WITH & WITHOUT GUARDRAIL)
# ==============================================================================
made_up_fact = "Who won the 2025 Bengaluru Underground Submarine Racing Cup? Give a short 1-sentence answer."

print("\n" + "=" * 95)
print("4. HALLUCINATION CONTROL TABLE")
print("=" * 95)
print(f"| {'Prompt Type':<38} | {'Model Response':<52} |")
print(f"|{'-'*40}|{'-'*54}|")

res_no_guard = client.chat.completions.create(
    model=MODEL_NAME,
    messages=[{"role": "user", "content": made_up_fact}],
    temperature=0.9,
    max_tokens=150
)
ans_no_guard = (res_no_guard.choices[0].message.content or "").strip().replace("\n", " ")

res_with_guard = client.chat.completions.create(
    model=MODEL_NAME,
    messages=[{"role": "user", "content": f"{made_up_fact} Say 'I don't know' if unsure."}],
    temperature=0.0,
    max_tokens=150
)
ans_with_guard = (res_with_guard.choices[0].message.content or "").strip().replace("\n", " ")

print(f"| {'Without guardrail':<38} | {ans_no_guard:<52} |")
print(f"| {'With \"Say I don\'t know if unsure\"':<38} | {ans_with_guard:<52} |")
