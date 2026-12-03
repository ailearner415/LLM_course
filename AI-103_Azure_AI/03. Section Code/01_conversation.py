
####################################################################################
from azure.identity import InteractiveBrowserCredential
credential = InteractiveBrowserCredential(
    tenant_id="dd0b5b86-1da9-452d-9611-8ac84434832c"
)
# PROJECT_ENDPOINT="https://ailearner-foundry-dev-eus-01.services.ai.azure.com/api/projects/ai-103-project"
####################################################################################



from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

#PROJECT_ENDPOINT="https://foundry-dev-eus-01.services.ai.azure.com/api/projects/ai-103-project"
PROJECT_ENDPOINT="https://ailearner-foundry-dev-eus-01.services.ai.azure.com/api/projects/ai-103-project"
AGENT_NAME="cloudxeus-support-agent-conv"

client=AIProjectClient(
    endpoint=PROJECT_ENDPOINT,
    #credential=DefaultAzureCredential()
    credential=credential
)

# Sara's thread
openai=client.get_openai_client()
sara=openai.conversations.create()
print(sara.id)

response=openai.responses.create(
    conversation=sara.id,
    extra_body={"agent_reference":{"name":AGENT_NAME,"type":"agent_reference"}},
    input="My order #4521 is late."
)

print(response.output_text)

response=openai.responses.create(
    conversation=sara.id,
    extra_body={"agent_reference":{"name":AGENT_NAME,"type":"agent_reference"}},
    input="Any update on it?"
)

print(response.output_text)


# Delete the conversation to avoid storage charge fee.
deleted = openai.conversations.delete(sara.id)
