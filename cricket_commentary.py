#cricket comentary using AI
#3 variable situation, batsman name , bowler name
# situation : batsman on strike, batsman name , bowler agent_name
# PromptTemplate : comentary 150 words
# prompt technique : style of comentary


from dotenv import load_dotenv
import os

from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

# Initialize Groq LLM
llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.3-70b-versatile",
    temperature=0.0
)

# Prompt Template
prompt = PromptTemplate(
    input_variables=["situation", "batsman_name", "bowler_name"],
    template="""
You are an expert cricket commentator.

Provide ball-by-ball commentary for the following situation.

Situation: {situation}
Batsman: {batsman_name}
Bowler: {bowler_name}

Instructions:
- Keep the commentary engaging and exciting
- Provide real-time commentary style
- Add expert analysis
- Keep it under 150 words
"""
)

# User Inputs
situation = input("Enter Situation: ")
batsman = input("Enter Batsman Name: ")
bowler = input("Enter Bowler Name: ")

# Generate Final Prompt
final_prompt = prompt.format(
    situation=situation,
    batsman_name=batsman,
    bowler_name=bowler
)

# Generate Commentary
response = llm.invoke(final_prompt)

# Display Output
print("\nGenerated Commentary:\n")
print(response.content)
