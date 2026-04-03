# Personal Research Assistant Agent

A LangChain agent using Google Gemini that helps with everyday tasks like checking time, calculations, word counting, and saving notes. Built with LangGraph's ReAct pattern.

## Tools Implemented

| Tool | Description | Why I chose it |
|------|-------------|----------------|
| `get_current_time` | Returns current date and time for any timezone | Essential for scheduling and time management |
| `calculate` | Safely evaluates mathematical expressions | Helps with quick calculations without opening calculator |
| `word_count` | Counts words in given text | Useful for essays, articles, and document review |
| `save_note` | Saves notes to local text files | Allows users to quickly save important information |

## How to Run

### Prerequisites
- Python 3.10+
- Google Gemini API key (free at https://aistudio.google.com)

### Setup Instructions

```bash
# 1. Clone the repository
git clone https://github.com/hetpatel652/langchain-agent-assignment.git
cd langchain-agent-assignment

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create .env file with your API key
echo GOOGLE_API_KEY=your-key-here > .env

# 5. Run the agent
python agent.py