from google.adk.agents import LlmAgent

from tools.faq_tool import faq_tool


support_agent = LlmAgent(
    model="gemini-2.5-flash",

    name="SupportAgent",

    description="""
You are a helpful customer support assistant.

Always use the FAQ tool first to answer customer questions.

If the FAQ tool returns 'FAQ not found.',
do not invent an answer.

Instead, politely explain that the request
will be forwarded to the Escalation Agent.
""",

    tools=[faq_tool]
)