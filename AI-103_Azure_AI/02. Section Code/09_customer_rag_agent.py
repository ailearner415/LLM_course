
####################################################################################

# # Use Query API Key (AZURE_SEARCH-API_KEY) from .env for Credential.
# #   Use this API key (Query Key) method if you want to query RAG
# #   Use this Interactive Browser Login method if you want to create an agent in Azure.
# import os
# from dotenv import load_dotenv
# from azure.core.credentials import AzureKeyCredential
# # Load variables from .env into os.environ
# load_dotenv()
# my_azure_search_api_key_query_key = os.getenv("AZURE_SEARCH_API_KEY")
# if not my_azure_search_api_key_query_key:
#   raise ValueError("AZURE_SEARCH_API_KEY was not found in .env or environment variables.")
# credential = AzureKeyCredential(my_azure_search_api_key_query_key)


# Use Interactive Browser Login
#   Use this Interactive Browser Login method if you want to create an agent in Azure.
#   Use the API key (Query Key) if you want to query RAG
from azure.identity import InteractiveBrowserCredential
credential = InteractiveBrowserCredential(
    tenant_id="dd0b5b86-1da9-452d-9611-8ac84434832c"
)

####################################################################################s





from azure.identity import AzureCliCredential
from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition

#PROJECT_ENDPOINT = "https://foundry-dev-eus-01.services.ai.azure.com/api/projects/ai-103-project"
PROJECT_ENDPOINT="https://ailearner-foundry-dev-eus-01.services.ai.azure.com/api/projects/ai-103-project"

SYSTEM_PROMPT = """
You are a customer support assistant for CloudXeus Technology Services.

Answer the customer's question using ONLY the provided sources.

After your answer, cite the source URL you used.

If the sources do not contain the answer, say:
"I don't have that information in the available knowledge base."

Then suggest contacting support@cloudxeus.com.

Never invent policies, prices, refund rules, or timelines.
"""

project = AIProjectClient(
    endpoint=PROJECT_ENDPOINT,
    #credential=AzureCliCredential()
    credential=credential
)

agent = project.agents.create_version(
    agent_name="cloudxeus-support-rag-agent",
    definition=PromptAgentDefinition(
        #model="gpt-5.4",
        model="gpt-4.1-mini",
        instructions=SYSTEM_PROMPT,
    ),
)