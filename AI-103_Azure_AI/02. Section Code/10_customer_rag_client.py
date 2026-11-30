####################################################################################

# Use Query API Key (AZURE_SEARCH-API_KEY) from .env for Credential.
#   Use this API key (Query Key) method if you want to query RAG
#   Use this Interactive Browser Login method if you want to create an agent in Azure.
import os
from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential
# Load variables from .env into os.environ
load_dotenv()
my_azure_search_api_key_query_key = os.getenv("AZURE_SEARCH_API_KEY")
if not my_azure_search_api_key_query_key:
  raise ValueError("AZURE_SEARCH_API_KEY was not found in .env or environment variables.")
credential = AzureKeyCredential(my_azure_search_api_key_query_key)


# # Use Interactiv Browser Login
# #   Use this Interactive Browser Login method if you want to create an agent in Azure.
# #   Use the API key (Query Key) if you want to query RAG
# from azure.identity import InteractiveBrowserCredential
# credential = InteractiveBrowserCredential(
#     tenant_id="dd0b5b86-1da9-452d-9611-8ac84434832c"
# )

from azure.identity import InteractiveBrowserCredential

####################################################################################s





from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from azure.search.documents import SearchClient
from azure.search.documents.models import VectorizableTextQuery

#PROJECT_ENDPOINT = "https://foundry-dev-eus-01.services.ai.azure.com/api/projects/ai-103-project"
PROJECT_ENDPOINT="https://ailearner-foundry-dev-eus-01.services.ai.azure.com/api/projects/ai-103-project"
#SEARCH_ENDPOINT = "https://cloudxeus-search01.search.windows.net"
SEARCH_ENDPOINT = "https://ailearner-search.search.windows.net"
#INDEX_NAME = "rag-1782198581571"
INDEX_NAME = "rag-1796053371788"
AGENT_NAME = "cloudxeus-support-rag-agent"    # This is created in 09_customer_rag_agent.py

project = AIProjectClient(
    endpoint=PROJECT_ENDPOINT,
    #credential=DefaultAzureCredential()
    credential=InteractiveBrowserCredential(     # We use interactive login here
        tenant_id="dd0b5b86-1da9-452d-9611-8ac84434832c"
    )
)

openai_client = project.get_openai_client()



# # This code does Not Work. Cannot reference foundry agent later. 
# from openai import AzureOpenAI
# openai_client = AzureOpenAI(
#     api_key=os.getenv("AZURE_OPENAI_API_KEY"),
#     azure_endpoint="https://ailearner-foundry-dev-eus-01.openai.azure.com/openai/v1",
#     api_version="2024-10-21"
# )





search_client = SearchClient(
    endpoint=SEARCH_ENDPOINT,
    index_name=INDEX_NAME,
    #credential=DefaultAzureCredential(),
    credential=credential,                      # We use API here.
)


def ask(question):
    # Step 1: Retrieve grounding data from Azure AI Search
    results = search_client.search(
        search_text=question,              # Keyword search part of the hybird search. Removing this line will omit the keyword text search
        vector_queries=[
            VectorizableTextQuery(
                text=question,             # Vector search part of the hybird search.
                k_nearest_neighbors=3,     # Limit only the results from vector search. But together with keyword search, it may return more than 3 results
                fields="text_vector",
            )
        ],
        select=["chunk", "title", "parent_id"],
        top=3,   # This ensures only Top 3 results are returned from the hybird search (Keyword search + vector search)
    )

    # Step 2: Convert search results into source text
    source_list = []

    for result in results:
        title = result.get("title", "Unknown source")
        parent_id = result.get("parent_id", "")
        chunk = result.get("chunk", "")

        source_text = f"""
[Source title: {title}]
[Parent ID: {parent_id}]
{chunk}
"""
        source_list.append(source_text)        

    sources = "\n\n".join(source_list)

    # Step 3: Build the grounded prompt for the agent
    prompt = f"""
You are a customer support agent for CloudXeus Technology Services.

Answer the customer question using only the sources provided below.
If the sources do not contain enough information, say that the knowledge base does not contain enough information.

Sources:
{sources}

Customer question:
{question}
"""

    print("\nPrompt sent to agent:\n")
    print(prompt)

    # Step 4: Ask the Foundry agent to answer using the sources
    response = openai_client.responses.create(
        extra_body={
            "agent_reference": {
                "name": AGENT_NAME,
                "type": "agent_reference"
            }
        },
        input=prompt,
    )

    return response.output_text


print(ask("Can I get my money back?"))