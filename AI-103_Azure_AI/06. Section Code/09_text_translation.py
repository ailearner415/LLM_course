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
my_foundry_endpoint = os.getenv("MS_FOUNDRY_ENDPOINT")
if not my_foundry_endpoint:
    raise ValueError("MS_FOUNDRY_ENDPOINT was not found in .env or environment variables.")
my_foundry_api_key = os.getenv("MS_FOUNDRY_API_KEY")
if not my_foundry_api_key:
    raise ValueError("MS_FOUNDRY_API_KEY was not found in .env or environment variables.")
# Code Block End - Finish getting OpenAI API key.
#
# You can reference api key using the following variable 
#            my_foundry_endpoint
#            my_foundry_api_key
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







import requests

# ENDPOINT = "https://foundry-dev-eus-01.services.ai.azure.com/"
# API_VERSION = "2025-10-01-preview"
# SUBSCRIPTION_KEY = ""


ENDPOINT = my_foundry_endpoint         
    # This is the Foundry resource endpoint. Not Azure Language resource endpoint
API_VERSION = "2025-10-01-preview"
SUBSCRIPTION_KEY = my_foundry_api_key  
    # This is the Foundry resource api. Not Azure Language resource api








def translate_text(text, targets, source_language):
    headers = {
        "Ocp-Apim-Subscription-Key": SUBSCRIPTION_KEY,
        "Content-Type": "application/json"
    }
    url = f"{ENDPOINT}translator/text/translate?api-version={API_VERSION}"
    
    body = {
        "inputs": [
            {
                "Text": text,
                "language": source_language,
                "targets": targets
            }
        ]
    }

    response = requests.post(url, headers=headers, json=body)
    response.raise_for_status()
    return response.json()


def main():
    text = (
        "Our VPN keeps dropping every 10 minutes since the last update. "
        "This is affecting our whole sales team."
    )
    targets = [
        {"language": "fr"},
        {"language": "ja"},
        {"language": "es"},
    ]
    source_language = "en"

    try:
        result = translate_text(text, targets, source_language)

        for t in result["value"][0]["translations"]:
            print(f"[{t['language']}] {t['text']}")

    except Exception as e:
        print(f"Translation failed: {e}")


if __name__ == "__main__":
    main()