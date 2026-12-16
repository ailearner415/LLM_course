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
my_azure_language_test_pii_redaction_endpoint = os.getenv("MS_AZURE_LANGUAGE_TEXT_PII_REDACTION_ENDPOINT")
# Code Block End - Finish getting OpenAI API key.
#
# You can reference api key using the following variable 
#            my_ms_gpt_6_luna_endpoint
#            my_ms_gpt_6_luna_api_key 
#            my_content_safety_endpoint
#            my_content_safety_api_key
#            my_azure_language_endpoint
#            my_azure_language_api_key 
#
# To get your Azure Foundry Endpoint and Key
#   ai.azure.com -> Models -> Click your model (gpt-6-luna) -> Click the Key icon
#        -> a. Copy the Endpoint and remove "api/projects/your-project/"  and remove "/responses" form URL.
#           b. Copy the api Key
# To get Azure AI Content Safety Endpoint and Key
#   portal.azure.com -> All resources 
#        -> Your Azure AI Content Safety resource (content-safety-dev-eus-01-ailearner415) 
#        -> Endpoint -> Click “Click here to manager keys”
#        -> Copy the Endpoint and API Key
#
# To get Azure Language Endpoint and Key. (You don't need to create any resource)
#   ai.azure.com -> Services -> Language -> Language Detection 
#
# To get Language Resource API (You must creat this resource first. For Agent and MCP)
#   portal.azure.com -> All resources -> Your Language resource (language-dev-eus-01-ailearner415)
#  
####################################################################################






from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

# endpoint = "https://foundry-dev-eus-01.services.ai.azure.com/"
# api_key=""

# client = TextAnalyticsClient(
#     endpoint=endpoint ,
#     credential=AzureKeyCredential(api_key),
# )



client = TextAnalyticsClient(
    endpoint=my_azure_language_endpoint ,
    credential=AzureKeyCredential(my_azure_language_api_key),
)








documents = [
    "Hi, this is Sarah Chen from Acme Logistics regarding ticket TKT-1042.",
    "Bonjour, je vous écris au sujet du ticket TKT-1042 concernant notre VPN.",
    "こんにちは、TKT-1042のチケットについてVPNの問題をご連絡しています。",
    "OK"
]

response=client.detect_language(documents)
results = [doc for doc in response if not doc.is_error]

for idx, doc in enumerate(results):
    primary = doc.primary_language
    print(f"--- Document {idx + 1}: \"{documents[idx][:40]}...\" ---")
    print(f"  Detected language: {primary.name} ({primary.iso6391_name})")
    print(f"  Confidence score: {primary.confidence_score:.2f}")
    print()

