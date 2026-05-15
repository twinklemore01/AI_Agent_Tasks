# topic tone target audiance in proffessional way less than 150 words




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
    input_variables=["tone", "target_audience", "topic"],
    template="""
You are an expert LinkedIn content creator.

Write a professional LinkedIn post using the details below.

Topic: {topic}
Tone: {tone}
Target Audience: {target_audience}

Instructions:
- Keep the post under 150 words
- Start with a strong hook
- Make it professional and engaging
- Add valuable insights
- End with a meaningful CTA or closing line
- Use LinkedIn-friendly formatting

- add appropriate emojis to each line
"""
)

# User Inputs
topic = input("Enter Topic: ")
tone = input("Enter Tone: ")
target_audience = input("Enter Target Audience: ")

# Generate Final Prompt
final_prompt = prompt.format(
    tone=tone,
    target_audience=target_audience,
    topic=topic
)

# Generate LinkedIn Post
response = llm.invoke(final_prompt)

# Display Output
print("\nGenerated LinkedIn Post:\n")
print(response.content)