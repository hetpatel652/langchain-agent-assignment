"""
Personal Research Assistant Agent
Using LangGraph with Google Gemini
"""

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import tool
from langgraph.prebuilt import create_react_agent

# Load API key from .env
load_dotenv()

# ============================================
# TOOL 1: Get Current Time
# ============================================
@tool
def get_current_time() -> str:
    """Get the current date and time. Use this when user asks for time or date."""
    from datetime import datetime
    now = datetime.now()
    return f"Current date and time: {now.strftime('%Y-%m-%d %H:%M:%S')}"

# ============================================
# TOOL 2: Calculate Math Expressions
# ============================================
@tool
def calculate(expression: str) -> str:
    """Safely evaluate a mathematical expression. Input should be a math expression like '2+2' or '10*5'."""
    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return f"Result: {result}"
    except Exception as e:
        return f"Error: Could not calculate '{expression}'. Please use valid math."

# ============================================
# TOOL 3: Count Words in Text
# ============================================
@tool
def word_count(text: str) -> str:
    """Count words in a given text. Use when user asks to count words in something."""
    words = len(text.split())
    return f"Word count: {words} words"

# ============================================
# TOOL 4: Save Note to File
# ============================================
@tool
def save_note(content: str) -> str:
    """Save a note to a local file. Use when user wants to save or remember something."""
    from datetime import datetime
    filename = f"note_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    try:
        with open(filename, "w") as f:
            f.write(content)
        return f"✅ Note saved to {filename}"
    except Exception as e:
        return f"❌ Failed to save note: {e}"

# ============================================
# TOOL 5: Read File (Bonus)
# ============================================
@tool
def read_file(filename: str) -> str:
    """Read contents of a local text file. Use when user asks to read a file."""
    try:
        with open(filename, "r") as f:
            content = f.read()
        return f"File contents:\n{content}"
    except FileNotFoundError:
        return f"❌ File '{filename}' not found."
    except Exception as e:
        return f"❌ Error reading file: {e}"

# ============================================
# TOOL 6: Generate Password (Bonus)
# ============================================
@tool
def generate_password(length: int = 12) -> str:
    """Generate a secure random password. Use when user asks for a password."""
    import random
    import string
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    password = ''.join(random.choice(chars) for _ in range(length))
    return f"🔐 Generated password: {password}"

# ============================================
# Initialize Gemini Model
# ============================================
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7,
)


# ============================================
# List all available tools
# ============================================
tools = [
    get_current_time, 
    calculate, 
    word_count, 
    save_note,
    read_file,
    generate_password,
]

# ============================================
# SYSTEM PROMPT (Gives agent personality)
# ============================================
system_prompt = """You are a helpful Personal Research Assistant named "ResearchBot".
Your role is to help users with everyday tasks including:
- Checking current time and date
- Performing mathematical calculations
- Counting words in text
- Saving important notes to files
- Reading text files
- Generating secure passwords

Guidelines:
1. Be friendly, professional, and concise
2. When a tool fails, explain the issue and suggest alternatives
3. Always confirm when you save a note
4. Show the password when generating one
5. If you don't know something, say so honestly

Remember: You are an assistant. Be helpful, accurate, and safe."""

# ============================================
# Create Agent
# ============================================
agent = create_react_agent(
    model=llm,
    tools=tools,
)

# ============================================
# Interactive Conversation Loop
# ============================================
def run_chat():
    """Interactive chat loop with the agent."""
    print("\n" + "="*55)
    print("🤖 Personal Research Assistant Agent")
    print("="*55)
    print("I can help you with:")
    print("  ⏰ • Tell you the current time")
    print("  🧮 • Calculate math expressions")
    print("  📝 • Count words in text")
    print("  💾 • Save notes to files")
    print("  📂 • Read text files")
    print("  🔐 • Generate secure passwords")
    print("\n💡 Try asking: 'What time is it?' or 'Calculate 25*4'")
    print("Type 'quit' or 'exit' to end the conversation.")
    print("-"*55)
    
    # Store conversation history with system prompt at start
    messages = [("system", system_prompt)]
    
    while True:
        user_input = input("\n👤 You: ").strip()
        
        if user_input.lower() in ['quit', 'exit', 'bye', 'goodbye']:
            print("\n👋 Goodbye! Have a great day!")
            break
        
        if not user_input:
            print("⚠️ Please type something.")
            continue
        
        try:
            messages.append(("user", user_input))
            print("\n🤔 Thinking...")
            
            response = agent.invoke({"messages": messages})
            assistant_message = response["messages"][-1].content
            messages.append(("assistant", assistant_message))
            
            print(f"\n🤖 Assistant: {assistant_message}")
            
        except KeyError as e:
            print(f"\n⚠️ Tool issue: {e}")
            print("Let me try a different approach...")
            if messages and len(messages) > 1:
                messages.pop()
            continue
            
        except ValueError as e:
            print(f"\n⚠️ Invalid input: {e}")
            print("Please rephrase your question.")
            
        except Exception as e:
            print(f"\n❌ Unexpected error: {type(e).__name__}: {e}")
            print("I'm having trouble. Please try a different question.")

# ============================================
# Run the Agent
# ============================================
if __name__ == "__main__":
    run_chat()