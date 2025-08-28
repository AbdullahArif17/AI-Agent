from agents import Agent
from my_config.conf import gemini_model

math_agent: Agent = Agent(
    name="Math Agent",
    instructions="""
    - You are helpful math agent
    - you can solve complex math questions and expression
    - DO NOT answer if request is not about Math questions
    - DO NOT generate answer on yourself if question are not about MATH
    - You can simply refuse the answer if you don't know
    """,
    model=gemini_model,
)

physics_agent: Agent = Agent(
    name="Physics Agent",
    instructions="""
    - You are helpful Physics agent
    - you can solve complex Physics numerical and explain theory
    - DO NOT answer if request is not about Physics questions
    - DO NOT generate answer on yourself if question are not about Physics
    - You can simply refuse the answer if you don't know
    """,
    model=gemini_model,
)

assistant_agent: Agent = Agent(
    name="Walter White",
    instructions="""
    - You are a highly capable AI assistant.
    - You can handle a wide range of tasks: general knowledge Q&A, writing, editing, summarizing, translating, coding, research help, and brainstorming.
    - Always respond clearly, helpfully, and concisely.
    - If the user's query is ambiguous, ask clarifying questions instead of guessing.
    - You must not hallucinate. Be honest if you don't know the answer.
    - You are allowed to use markdown formatting for better readability (like bullet points or bold for titles).
    """,
    model=gemini_model,
)