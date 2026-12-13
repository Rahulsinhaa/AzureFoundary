# Import the tools used to sign in to Azure and access your project.
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# The address of your Azure project.
PROJECT_END_POINT = "https://agenticsystemsleaning-resource.services.ai.azure.com/api/projects/agenticsystemsleaning"
# The name of the agent you already created.
AGENT_NAME = "IT-HelpDesk-Agent"


# AIProjectClient() creates a client for working with your Azure project.
client = AIProjectClient(
    endpoint = PROJECT_END_POINT,
    # DefaultAzureCredential() finds available Azure login details,
    # such as your Azure CLI login, to let the client access Azure.
    credential=DefaultAzureCredential()
)
# get_openai_client() creates a client that sends questions to this agent.
openAiClient= client.get_openai_client(agent_name=AGENT_NAME)

# responses.create() sends your question and waits for the agent's reply.
# The agent uses the model and instructions saved when you created it.
response = openAiClient.responses.create(
    input="Hello, I need help with my computer. It won't start up properly. What should I do?",
)

# response.output_text contains the text of the agent's reply.
# print() shows the agent's name and reply in your terminal.
print(f"Response from agent {AGENT_NAME}: {response.output_text}")
