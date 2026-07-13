import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

memory = [
    {
        "role": "system", 
        "content": "You are a concise assistant. Remember facts the user tells you."
    }
]

print("🤖 Secure STREAMING Memory Loop Active. Type 'quit' to stop.\n")

while True:
    user_text = input("You: ").strip()
    if user_text.lower() == "quit":
        break
    if not user_text:
        continue

    memory.append({"role": "user", "content": user_text})

    # Print the prefix first, keeping the cursor on the same line
    print("AI: ", end="", flush=True)

    # 1. Trigger the stream toggle
    streamResponse = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=memory,
        stream=True  # Tells OpenAI to stream tokens instantly
    )
    
    # 2. Accumulate the text dynamically as chunks arrive
    full_reply = ""
    for chunk in streamResponse:
        if chunk.choices[0].delta.content is not None:
            token = chunk.choices[0].delta.content
            print(token, end="", flush=True) # Print token immediately without newlines
            full_reply += token

    print("\n") # Drop to a new line when the streaming ends
    
    # 3. Append the fully built response to memory for the next loop
    memory.append({"role": "assistant", "content": full_reply})