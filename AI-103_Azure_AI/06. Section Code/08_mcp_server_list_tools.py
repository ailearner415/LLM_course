################  MS Foundry Model API KEY & Content Safety API Key  ###############
import os
from dotenv import load_dotenv
# Load variables from .env into os.environ
load_dotenv()
my_ms_gpt_6_luna_endpoint = os.getenv("MS_GPT_6_LUNA_ENDPOINT")
if not my_ms_gpt_6_luna_endpoint:
    raise ValueError("MS_GPT_6_LUNA_ENDPOINT was not found in .env or environment variables.")
my_ms_gpt_6_luna_api_key = os.getenv("MS_GPT_6_LUNA_API_KEY")
if not my_ms_gpt_6_luna_api_key:
    raise ValueError("MS_GPT_6_LUNA_API_KEY was not found in .env or environment variables.")
my_content_safety_endpoint = os.getenv("MS_CONTENT_SAFETY_ENDPOINT")
if not my_content_safety_endpoint:
    raise ValueError("MS_CONTENT_SAFETY_ENDPOINT was not found in .env or environment variables.")
my_content_safety_api_key = os.getenv("MS_CONTENT_SAFETY_API_KEY")
if not my_content_safety_api_key:
    raise ValueError("MS_CONTENT_SAFETY_API_KEY was not found in .env or environment variables.")
my_azure_language_endpoint = os.getenv("MS_AZURE_LANGUAGE_ENDPOINT")
if not my_azure_language_endpoint:
    raise ValueError("MS_AZURE_LANGUAGE_ENDPOINT was not found in .env or environment variables.")
my_azure_language_api_key = os.getenv("MS_AZURE_LANGUAGE_API_KEY")
if not my_azure_language_api_key:
    raise ValueError("MS_AZURE_LANGUAGE_API_KEY was not found in .env or environment variables.")

my_azure_language_in_foundry_tools_endpoint = os.getenv("MS_AZURE_LANGUAGE_IN_FOUNDRY_TOOLS_ENDPOINT")
if not my_azure_language_in_foundry_tools_endpoint:
    raise ValueError("MS_AZURE_LANGUAGE_IN_FOUNDRY_TOOLS_ENDPOINT was not found in .env or environment variables.")
my_azure_language_in_foundry_tools_api_key = os.getenv("MS_AZURE_LANGUAGE_IN_FOUNDRY_TOOLS_API_KEY")
if not my_azure_language_in_foundry_tools_api_key:
    raise ValueError("MS_AZURE_LANGUAGE_IN_FOUNDRY_TOOLS_API_KEY was not found in .env or environment variables.")
# Code Block End - Finish getting OpenAI API key.
#
# You can reference api key using the following variable 
#            my_ms_gpt_6_luna_endpoint
#            my_ms_gpt_6_luna_api_key 
#            my_content_safety_endpoint
#            my_content_safety_api_key
#            my_azure_language_endpoint
#            my_azure_language_api_key 
#            my_azure_language_in_foundry_tools_endpoint
#            my_azure_language_in_foundry_tools_api_key
#
# To get your Azure Foundry Endpoint and Key
#   ai.azure.com -> Models -> Click your model (gpt-6-luna) -> Click the Key icon
#        -> a. Copy the Endpoint and remove "api/projects/your-project/"  and remove "/responses" form URL.
#           b. Copy the api Key
# To
#   portal.azure.com -> All resources 
#        -> Your Azure AI Content Safety resource (content-safety-dev-eus-01-ailearner415) 
#        -> Endpoint -> Click “Click here to manager keys”
#        -> Copy the Endpoint and API Key
####################################################################################






# pip install mcp
import asyncio
import httpx

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client


# FOUNDRY_RESOURCE_NAME = "foundry-dev-eus-01"

# LANGUAGE_MCP_URL = (
#     f"https://{FOUNDRY_RESOURCE_NAME}.cognitiveservices.azure.com"
#     f"/language/mcp?api-version=2025-11-15-preview"
# )

# SUBSCRIPTION_KEY = ""



LANGUAGE_MCP_URL = my_azure_language_in_foundry_tools_endpoint
    # This is the Language resource endpoint
SUBSCRIPTION_KEY = my_azure_language_in_foundry_tools_api_key
    # This is the Language resource api








async def list_language_mcp_tools():
    headers = {
        "Ocp-Apim-Subscription-Key": SUBSCRIPTION_KEY
    }

    timeout = httpx.Timeout(
        timeout=30.0,
        read=300.0
    )

    async with httpx.AsyncClient(headers=headers, timeout=timeout) as http_client:
        async with streamable_http_client(
            url=LANGUAGE_MCP_URL,
            http_client=http_client,
            terminate_on_close=True,
        #) as (read_stream, write_stream, _):  
        ) as (read_stream, write_stream):     # read_stream is used to receive messages from the MCP server.
                                              # write stream is used to send messages to the MCP server.

            async with ClientSession(read_stream, write_stream) as session:
                await session.initialize()

                result = await session.list_tools()  # List all tools within the session.

                print(f"Found {len(result.tools)} tool(s) on the Azure Language MCP server:\n")

                for tool in result.tools:
                    print(f"• {tool.name}")
                    print(f"  {tool.description}")
                    print()


if __name__ == "__main__":
    asyncio.run(list_language_mcp_tools())