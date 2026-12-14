from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import FunctionTool, PromptAgentDefinition
from azure.ai.projects.models import WebSearchTool;

PROJECT_END_POINT= "https://agenticsystemsleaning-resource.services.ai.azure.com/api/projects/agenticsystemsleaning";
AGENT_NAME = "IT-HelpDesk-Agent"
DEPLOYMENT_NAME = "gpt-4.1-mini"


client = AIProjectClient(
    endpoint = PROJECT_END_POINT,
    credential=DefaultAzureCredential()
)

# Define the tools available to the agent
tools = [FunctionTool(
    name="get_vpn_troubleshooting_steps",
    description="=get troubleshooting steps for VPN connectivity issues.",
    parameters={
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "The IT issue or search query."
            }
        },
        "required": ["query"]
    }
), FunctionTool(
    name="get_password_reset_type",
    description="Get the type of password reset required.",
    parameters={
        "type": "object",
        "properties": {},
        "required": [],
        "additionalProperties":False
    }
), FunctionTool(
    name="get_vpn_troubleshooting_steps",
    description="Get troubleshooting steps for VPN connectivity issues.",
    parameters={
        "type": "object",
        "properties": {},
        "required": [],
        "additionalProperties":False
    }
)]

agent = client.agents.create_version(
    agent_name = AGENT_NAME,
    definition=PromptAgentDefinition(
        model=DEPLOYMENT_NAME,
        instructions = "give me the lastest score of india vrs Sri Lanka cricket match",  
        tools = tools

    )
)

print(f"Agent {AGENT_NAME} created with deployment {DEPLOYMENT_NAME}.")
print(f"Agent version status: {agent.status}")
print(f"Agent version created at: {agent.created_at}")
