
####################################################################################
from azure.identity import InteractiveBrowserCredential
credential = InteractiveBrowserCredential(
    tenant_id="dd0b5b86-1da9-452d-9611-8ac84434832c"
)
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
    index_name="rag-1795854613266",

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











# from azure.search.documents.indexes import SearchIndexClient
# index_client = SearchIndexClient(
#     endpoint="https://ailearner-search.search.windows.net",
#     credential=credential
# )

# index = index_client.get_index("rag-1795854613266")

# print("Index:", index.name)
# print("\nFields:")

# for field in index.fields:
#     print(f"\nName:       {field.name}")
#     print(f"Type:       {field.type}")
#     print(f"Searchable: {field.searchable}")
#     print(f"Retrievable:{field.hidden is False if field.hidden is not None else 'Not specified'}")
#     print(f"Key:        {field.key}")






# # Retrieve all document keys using search
# results = search_client.search(
#     search_text="*",
#     select=["chunk_id"],
#     top=10
# )

# keys = [r["chunk_id"] for r in results]

# print("Document keys:", keys)

# # Try retrieving the first document directly
# if keys:
#     document = search_client.get_document(key=keys[0])
#     print("\nRetrieved document:")
#     print(document)
# else:
#     print("Search returned no document keys.")







# count_results = search_client.search(
#     search_text="*",
#     top=0,
#     include_total_count=True,
# )
# print("Total documents in index:", count_results.get_count())