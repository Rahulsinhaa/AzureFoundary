from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition

PROJECT_END_POINT= "https://agenticsystemsleaning-resource.services.ai.azure.com/api/projects/agenticsystemsleaning";
AGENT_NAME = "IT-HelpDesk-Agent"
DEPLOYMENT_NAME = "gpt-4.1-mini"


client = AIProjectClient(
    endpoint = PROJECT_END_POINT,
    credential=DefaultAzureCredential()
)


agent = client.agents.create_version(
    agent_name = AGENT_NAME,
    definition=PromptAgentDefinition(
        model=DEPLOYMENT_NAME,
        instructions = "You are a helpful IT helpdesk agent. You will answer questions about IT support and troubleshooting.",  

    )
)

print(f"Agent {AGENT_NAME} created with deployment {DEPLOYMENT_NAME}.")
print(f"Agent version status: {agent.status}")
print(f"Agent version created at: {agent.created_at}")
