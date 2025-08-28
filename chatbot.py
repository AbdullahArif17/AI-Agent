import chainlit as cl
from agents import Runner
from my_agent.teacher import math_agent , physics_agent

@cl.on_chat_start
async def start_chat():
    await cl.Message(
        content="Hello! I am your AI tutor. Do you need help with Math or English?"
    ).send()

@cl.on_message
async def handle_message(message: cl.Message):
    # Dynamically decide based on input
    # For now, we use math_teacher as example
    result = await Runner.run(math_agent, message.content)
    await cl.Message(content=result.final_output).send()
