
###################  MS Foundry Interactive Browser Credential  ####################
from azure.identity import InteractiveBrowserCredential
credential = InteractiveBrowserCredential(
    tenant_id="dd0b5b86-1da9-452d-9611-8ac84434832c"
)
my_endpoint="https://ailearner-foundry-dev-eus-02.services.ai.azure.com/api/projects/rg-ai103-proj"
####################################################################################





from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
import base64

#PROJECT_ENDPOINT = "https://foundry-dev-eus-01.services.ai.azure.com/api/projects/ai-103-project"
PROJECT_ENDPOINT = my_endpoint

project = AIProjectClient(
    endpoint=PROJECT_ENDPOINT,
    #credential=DefaultAzureCredential(),
    credential=credential,
)

openai = project.get_openai_client()

with open("sales_data.png", "rb") as f:
    b64 = base64.b64encode(f.read()).decode("utf-8")

response = openai.responses.create(
    #model="gpt-5.4",
    model="gpt-6-luna",
    input=[{
        "role": "user",
        "content": [
            {"type": "input_text",
             "text": "Generate a summary based on the content in the attached image"},
            {"type": "input_image",
             "image_url": f"data:image/png;base64,{b64}"},
        ],
    }],
)

print(response.output_text)