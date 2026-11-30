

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

####################################################################################s





from azure.identity import DefaultAzureCredential
from azure.search.documents import SearchClient

search_client = SearchClient(
    # Get Foundry IQ (Azure AI Search) Endpoint
    #   Your_Foundry_IQ_(Azure_AI_Search)_Resource -> Overview -> Url
    #endpoint="https://cloudxeus-search01.search.windows.net",
    endpoint="https://ailearner-search.search.windows.net",

    # Get Foundry IQ (Azure AI Search) index name
    #   Your_Foundry_IQ_(Azure_AI_Search)_Resource -> Search management -> Indexes -> Name
    #index_name="rag-1782198581571",
    #index_name="rag-1795854613266",
    index_name="rag-1796053371788",

    #credential=DefaultAzureCredential(),
    credential=credential,
)

results = search_client.search(
    search_text="refund",
    select=["chunk", "title"],
)

for result in results:
    print(f"Score:  {result['@search.score']:.4f}")
    print(f"Source: {result['title']}")
    print(f"Text:   {result['chunk']}")
    print("---")

    