# Secure Streaming CLI Chatbot

A production-ready Python command-line interface (CLI) chatbot built with the official OpenAI API. It features real-time token streaming, stateful conversation memory across turns, and secure environment variable management.

## Key Features
- **Stateful Memory:** Tracks conversation context dynamically across turns using a structured message queue.
- **Real-Time Streaming:** Chunks tokens instantly as they generate for zero-latency user experiences.
- **Security Primitives:** Binds `python-dotenv` to isolate active secret keys and prevent exposure leaks.

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_GITHUB_USERNAME/secure-cli-chatbot.git](https://github.com/YOUR_GITHUB_USERNAME/secure-cli-chatbot.git)
   cd secure-cli-chatbot