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

my_azure_speech_endpoint = os.getenv("MS_AZURE_SPEECH_ENDPOINT") # Use Foundry API Key


my_foundry_endpoint = os.getenv("MS_FOUNDRY_ENDPOINT")
if not my_foundry_endpoint:
    raise ValueError("MS_FOUNDRY_ENDPOINT was not found in .env or environment variables.")
my_foundry_api_key = os.getenv("MS_FOUNDRY_API_KEY")
if not my_foundry_api_key:
    raise ValueError("MS_FOUNDRY_API_KEY was not found in .env or environment variables.")
my_foundry_project_endpoint = os.getenv("MS_FOUNDRY_PROJECT_ENDPOINT")
if not my_foundry_project_endpoint:
    raise ValueError("MS_FOUNDRY_PROJECT_ENDPOINT was not found in .env or environment variables.")
# Code Block End - Finish getting OpenAI API key.
#
# You can reference api key using the following variable 
#            my_foundry_endpoint
#            my_foundry_api_key
#            my_foundry_project_endpoint
#
#            my_ms_gpt_6_luna_endpoint
#            my_ms_gpt_6_luna_api_key 
#            my_content_safety_endpoint
#            my_content_safety_api_key
#            my_azure_language_endpoint
#            my_azure_language_api_key 
#            
#            my_azure_speech_endpoint      # Use Foundry API KEY (my_foundry_api_key)
#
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


##########  Agent Instructions for the Agent CloudXeous Support  ##########
# You are invoice review agent for CloudXeus Technology Services.

# Your job is to review invoice data that has already been extracted by Azure Content Understanding.

# Do not claim that you reviewed the original PDF directly. You only review the extracted fields provided in the prompt.

# For every invoice review, produce the following sections:

# 1. Invoice summary
# Summarize the invoice in simple business language.

# 2. Approval status
# Choose one of the following:
# - Ready for approval
# - Send for manual review
# - Request missing information

# 3. Issues found
# List missing, inconsistent, unusual, or unclear information.
# If no issues are found. say "No major issues found based on the provided information".
###########################################################################







from azure.core.credentials import AzureKeyCredential
from azure.ai.contentunderstanding import ContentUnderstandingClient
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

# endpoint="https://foundry-dev-eus-01.services.ai.azure.com/"
# api_key=""

# client=ContentUnderstandingClient(
#     endpoint=endpoint,
#     credential=AzureKeyCredential(api_key)
# )


client=ContentUnderstandingClient(
    endpoint=my_foundry_endpoint,          
    credential=AzureKeyCredential(my_foundry_api_key)
)






file_path = "cloudxeus_sample_invoice.pdf"

with open(file_path, "rb") as file:
    poller=client.begin_analyze_binary(
        analyzer_id="prebuilt-invoice",
        binary_input=file,
        content_type="application/pdf"
    )

result = poller.result()
print("Analysis completed.")

content = result["contents"][0]
fields = content["fields"]

invoice_details = ""

for field_name, field_data in fields.items():
    invoice_details += f"{field_name}: {field_data}\n"

# Calling the agent

#PROJECT_ENDPOINT="https://foundry-dev-eus-01.services.ai.azure.com/api/projects/ai-103-project"
PROJECT_ENDPOINT=my_foundry_project_endpoint


AGENT_NAME ="cloudxeus-support"
# project = AIProjectClient(
#     endpoint=PROJECT_ENDPOINT,
#     credential=DefaultAzureCredential(),
# )


from azure.identity import InteractiveBrowserCredential
credential = InteractiveBrowserCredential(
    tenant_id="dd0b5b86-1da9-452d-9611-8ac84434832c"
)

project = AIProjectClient(
    endpoint=my_foundry_project_endpoint,
        # Use Foundry Projeect Endpoint here instead of Foundry Resource Endpoint,
        # because we will call Agent defined in Foundry
        # If we call Azure service, then we use Foundry Resource Endpoint instead.
    credential=credential,
        # We cannot call Foundry Agent using API key. 
        # We use Interactive Browser Credential to log in.
)










openai = project.get_openai_client()

response = openai.responses.create( 
    extra_body={
        "agent_reference": {
            "name": AGENT_NAME,
            "type": "agent_reference"
        }
    },
    input=f"""
Review this invoice using only the extracted fields below.

Your task:
1. Summarize the invoice in business-friendly language.
2. Provide an approval status.
3. Identify any issues found.
4. Recommend the next step.

Extracted invoice fields:
{invoice_details}
"""
)

print("\n--- Agent Invoice Review ---")
print(response.output_text)
