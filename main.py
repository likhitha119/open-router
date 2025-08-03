import requests

# OpenRouter API Configuration
OPENROUTER_API_KEY = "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"  # 🔑 Get it from https://openrouter.ai/keys
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"

# Choose a FREE model (e.g., "mistralai/mistral-7b-instruct")
MODEL_NAME = "mistralai/mistral-7b-instruct"  # 🆓 Free model

def chat_with_openrouter():
    
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "HTTP-Referer": "https://your-site.com",  # Required by OpenRouter
        "X-Title": "My AI Chatbot"  # Optional
    }
    
    conversation = []
    print("\n🤖 OpenRouter ChatBot (Type 'quit' to exit)\n" + "-" * 40)

    while True:
        user_input = input("\n👤 You: ").strip()
        
        if user_input.lower() in ["quit", "exit"]:
            print("\n🤖 Bot: Goodbye! 👋")
            break
        
        conversation.append({"role": "user", "content": user_input})
        
        try:
            response = requests.post(
                OPENROUTER_API_URL,
                headers=headers,
                json={
                    "model": MODEL_NAME,
                    "messages": conversation,
                    "temperature": 0.7,
                },
                timeout=15
            )
            
            if response.status_code == 402:
                print("\n❌ ERROR: Free quota exceeded. Try another model or add credits.")
                break
                
            response.raise_for_status()
            bot_reply = response.json()["choices"][0]["message"]["content"]
            print(f"\n🤖 {MODEL_NAME}: {bot_reply}")
            conversation.append({"role": "assistant", "content": bot_reply})
            
        except Exception as e:
            print(f"\n⚠️ Error: {str(e)}")
            if hasattr(e, 'response'):
                print(f"🔍 API Response: {e.response.text}")

if __name__ == "__main__":
    # Auto-install requests if missing
    try:
        import requests
    except ImportError:
        import sys
        import subprocess

        print("🔧 Installing 'requests'...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "requests"])
        import requests
    
    chat_with_openrouter()