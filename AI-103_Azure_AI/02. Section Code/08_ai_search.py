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
    index_name="rag-1795854613266",

    credential=DefaultAzureCredential(),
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