import os
import requests
import json

class GroqChatbot:
    def __init__(self, api_key=None):
        """Initialize Groq chatbot with API key"""
        self.api_key = api_key or os.getenv("GROQ_API_KEY")
        if not self.api_key:
            print("No GROQ_API_KEY found. Please set it as an environment variable or pass it to the constructor.")
            print("You can get a free API key from: https://console.groq.com/")
            return
        
        # Groq free models - these are available with free tier
        self.available_models = {
            "1": "llama3-8b-8192",      # Llama 3 8B - Fast and efficient
            "2": "llama3.1-8b-8192",    # Llama 3.1 8B - Improved version
            "3": "llama3.1-70b-8192",   # Llama 3.1 70B - More capable (limited free tier)
            "4": "mixtral-8x7b-32768",  # Mixtral 8x7B - Good performance
            "5": "gemma2-9b-it"         # Gemma 2 9B - Google's model
        }
        
        self.base_url = "https://api.groq.com/openai/v1/chat/completions"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        # Select default model
        self.current_model = self.available_models["1"]
        print(f"Groq Chatbot initialized with model: {self.current_model}")
    
    def list_models(self):
        """Display available models"""
        print("\nAvailable Groq Models (Free Tier):")
        print("-" * 40)
        for key, model in self.available_models.items():
            print(f"{key}. {model}")
        print("-" * 40)
    
    def change_model(self, model_choice):
        """Change the current model"""
        if model_choice in self.available_models:
            self.current_model = self.available_models[model_choice]
            print(f"Switched to model: {self.current_model}")
            return True
        else:
            print("Invalid model choice. Use list_models() to see available options.")
            return False
    
    def chat(self, message, system_prompt="You are a helpful AI assistant."):
        """Send a message to Groq API and get response"""
        if not self.api_key:
            return "Error: No API key configured"
        
        payload = {
            "model": self.current_model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": message}
            ],
            "temperature": 0.7,
            "max_tokens": 1024
        }
        
        try:
            response = requests.post(
                self.base_url,
                headers=self.headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"]
            else:
                error_msg = f"API Error {response.status_code}: {response.text}"
                if response.status_code == 401:
                    error_msg += "\nCheck your API key"
                elif response.status_code == 429:
                    error_msg += "\nRate limit exceeded - try again later"
                return error_msg
                
        except requests.exceptions.RequestException as e:
            return f"Network Error: {str(e)}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def interactive_chat(self):
        """Start interactive chat session"""
        if not self.api_key:
            print("Cannot start chat without API key")
            return
        
        print("\n" + "="*50)
        print("Groq Chatbot - Interactive Mode")
        print("Commands: 'exit', 'quit', 'models', 'change <number>', 'help'")
        print("="*50)
        
        while True:
            try:
                user_input = input("\nYou: ").strip()
                
                if user_input.lower() in ['exit', 'quit']:
                    print("Goodbye!")
                    break
                elif user_input.lower() == 'models':
                    self.list_models()
                    continue
                elif user_input.lower().startswith('change '):
                    try:
                        model_num = user_input.split()[1]
                        self.change_model(model_num)
                    except:
                        print("Usage: change <number> (e.g., change 2)")
                    continue
                elif user_input.lower() == 'help':
                    print("\nAvailable commands:")
                    print("- 'exit' or 'quit': End the chat")
                    print("- 'models': Show available models")
                    print("- 'change <number>': Switch to a different model")
                    print("- 'help': Show this help message")
                    continue
                elif not user_input:
                    continue
                
                print("Thinking...")
                response = self.chat(user_input)
                print(f"\nGroq ({self.current_model}): {response}")
                
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")

def main():
    """Main function to run the chatbot"""
    print("Welcome to Groq Chatbot!")
    print("Using free Groq models - no credit card required!")
    
    # Try to get API key from environment
    api_key = os.getenv("GROQ_API_KEY")
    
    if not api_key:
        print("\nNo GROQ_API_KEY environment variable found.")
        print("You can:")
        print("1. Set it: $env:GROQ_API_KEY='your_api_key_here'")
        print("2. Enter it now (it won't be saved)")
        
        choice = input("\nEnter API key now? (y/n): ").lower().strip()
        if choice == 'y':
            api_key = input("Enter your Groq API key: ").strip()
            if not api_key:
                print("No API key provided. Exiting...")
                return
        else:
            print("Please set GROQ_API_KEY environment variable and run again.")
            print("Get your free API key from: https://console.groq.com/")
            return
    
    # Create and run chatbot
    chatbot = GroqChatbot(api_key)
    
    if api_key:
        # Show available models
        chatbot.list_models()
        
        # Start interactive chat
        chatbot.interactive_chat()

if __name__ == "__main__":
    main()
