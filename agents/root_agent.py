from google.adk.agents import SequentialAgent

from agents.support_agent import support_agent
from agents.escalation_agent import escalation_agent


root_agent = SequentialAgent(
    name="CustomerSupportWorkflow",

    sub_agents=[
        support_agent,
        escalation_agent
    ]
)