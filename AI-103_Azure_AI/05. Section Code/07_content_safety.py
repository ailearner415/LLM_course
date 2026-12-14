
########################  MS Foundry Content Safety API Key  ########################
import os
from dotenv import load_dotenv
# Load variables from .env into os.environ
load_dotenv()
my_ms_gpt_6_luna_api_key = os.getenv("MS_GPT_6_LUNA_API_KEY")
if not my_ms_gpt_6_luna_api_key:
  raise ValueError("OPENAI_API_KEY was not found in .env or environment variables.")
my_endpoint="https://ailearner-foundry-dev-eus-02.services.ai.azure.com/openai/v1"
my_content_safety_endpoint = os.getenv("MS_CONTENT_SAFETY_ENDPOINT")
my_content_safety_api_key = os.getenv("MS_CONTENT_SAFETY_API_KEY")
# Code Block End - Finish getting OpenAI API key.
#
# You can reference api key using the following variable 
#            my_api_key
#
# To get your Azure Foundry Endpoint and Key
#   ai.azure.com -> Models -> Click your model (gpt-6-luna) -> Click the Key icon
#        -> a. Copy the Endpoint and remove "api/projects/your-project/"  and remove "/responses" form URL.
#           b. Copy the api Key
####################################################################################





# pip install azure.ai.contentsafety
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

from azure.ai.contentsafety import ContentSafetyClient
from azure.core.credentials import AzureKeyCredential
from azure.ai.contentsafety.models import AnalyzeImageOptions, ImageData

# CONTENT_SAFETY_ENDPOINT = "https://content-safety-dev-eus-01.cognitiveservices.azure.com/"
# CONTENT_SAFETY_KEY=""

CONTENT_SAFETY_ENDPOINT = my_content_safety_endpoint
CONTENT_SAFETY_KEY=my_content_safety_api_key 




content_safety_client = ContentSafetyClient(
    endpoint=CONTENT_SAFETY_ENDPOINT,
    credential=AzureKeyCredential(CONTENT_SAFETY_KEY)
)
IMAGE_PATH = "support.png"

with open(IMAGE_PATH, "rb") as f:
    image_bytes = f.read()

image_request = AnalyzeImageOptions(
    image=ImageData(content=image_bytes)
)

moderation_result = content_safety_client.analyze_image(image_request)

print("Image moderation result:")
for category_result in moderation_result.categories_analysis:
    print(category_result.category, category_result.severity)