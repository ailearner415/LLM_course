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
# Code Block End - Finish getting OpenAI API key.
#
# You can reference api key using the following variable 
#            my_ms_gpt_6_luna_endpoint
#            my_ms_gpt_6_luna_api_key 
#            my_content_safety_endpoint
#            my_content_safety_api_key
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






# from azure.identity import DefaultAzureCredential
# from azure.ai.projects import AIProjectClient

# endpoint = "https://foundry-dev-eus-01.services.ai.azure.com/api/projects/ai-103-project"
# deployment_name = "gpt-5.4"

# project = AIProjectClient(
#     endpoint=endpoint,
#     credential=DefaultAzureCredential(),
# )

# openai = project.get_openai_client()




from openai import OpenAI
endpoint = my_ms_gpt_6_luna_endpoint
deployment_name = "gpt-6-luna"
openai = OpenAI(
    base_url=my_ms_gpt_6_luna_endpoint,
    api_key=my_ms_gpt_6_luna_api_key,
)






source_text = """
Hi team, our VPN keeps dropping every 10 minutes since the last update.
This is affecting our whole sales team and we need this fixed today.
"""

def translate(text: str, target_language: str) -> str:
    system_prompt = f"""
    You are a professional translator. Translate the user's text into
    {target_language}. Preserve the original line breaks and formatting.
    Preserve the tone and register of the original (e.g. formal, urgent,
    casual) rather than producing a flat, literal, word-for-word translation.

    Respond in exactly this plain-text format, with no extra commentary:

    SOURCE LANGUAGE: <detected source language>
    TRANSLATION: <the translated text>
    """

    response = openai.responses.create(
        model=deployment_name,
        input=[
            {"type": "message", "role": "system", "content": system_prompt},
            {"type": "message", "role": "user", "content": text}
        ]
    )
    return response.output_text

for target in ["French", "Japanese"]:
    print(f"--- Translating to {target} ---")
    print(translate(source_text, target))
    print()