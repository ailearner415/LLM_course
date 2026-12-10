###############################  MS Foundry API Key  ###############################
import os
from dotenv import load_dotenv
# Load variables from .env into os.environ
load_dotenv()
my_ms_gpt_6_luna_api_key = os.getenv("MS_GPT_6_LUNA_API_KEY")
if not my_ms_gpt_6_luna_api_key:
  raise ValueError("OPENAI_API_KEY was not found in .env or environment variables.")
my_endpoint="https://ailearner-foundry-dev-eus-02.services.ai.azure.com/openai/v1"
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



from openai import OpenAI
import base64
from pathlib import Path


#endpoint = "https://foundry-dev-eus-01.services.ai.azure.com/openai/v1"
#api_key = ""
#IMAGE_DEPLOYMENT_NAME = "gpt-image-2"

endpoint = my_endpoint
api_key = my_ms_gpt_6_luna_api_key
IMAGE_DEPLOYMENT_NAME = "gpt-image-1-mini"





client = OpenAI(
    base_url=endpoint,
    api_key=api_key
)


response=client.images.generate(
    model=IMAGE_DEPLOYMENT_NAME,
    prompt=(
        "Create a professional training image for an online course. "
        "Show a modern AI application dashboard with charts, documents, "
        "and an AI assistant helping business users. "
        "Use a clean corporate style suitable for a Microsoft Azure AI course."
    ),
    n=1,
    size="1024x1024",
    #quality="medium",
    quality="low",
    output_format="png"
)

image_base64 = response.data[0].b64_json
image_bytes = base64.b64decode(image_base64)

#output_path = Path("generated_image.png")
output_path = Path("generated_image_2.png")
output_path.write_bytes(image_bytes)

print(f"Image saved to: {output_path}")
