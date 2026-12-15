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





from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
import json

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






ticket_text = """
Subject: VPN disconnect issue - escalation needed

Hi team, this is Sarah Chen from Acme Logistics writing in again about
ticket TKT-1042. Our Gold-tier SLA promises a 4 hour response time, and
we are now at hour 6 with no update. The VPN client keeps dropping every
10 minutes on our Windows fleet since the rollout of CloudXeus Connect
v3.2 last Tuesday. If this isn't resolved by end of day Friday we will
be requesting the $500 SLA breach credit outlined in our contract.
"""

system_prompt = """
You are a text analysis engine for CloudXeus support tickets.
Read the ticket text and respond with ONLY a JSON object containing:
- "entities": a list of objects, each with "text" and "category"
  (categories: person, organization, date, product, ticket_id, sla_tier, monetary_amount)
- "topics": a list of short topic labels describing what the ticket is about

Respond with JSON only. Do not include any other text.
"""

extraction_schema = {
    "type": "object",
    "properties": {
        "entities": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "text": {
                        "type": "string",
                        "description": "The exact substring as it appears in the source text"
                    },
                    "category": {
                        "type": "string",
                        "enum": [
                            "person",
                            "organization",
                            "date",
                            "product",
                            "ticket_id",
                            "sla_tier",
                            "monetary_amount"
                        ]
                    }
                },
                "required": ["text", "category"],
                "additionalProperties": False
            }
        },
        "topics": {
            "type": "array",
            "items": {"type": "string"},
            "description": "Short labels (2-4 words) describing what the text is about"
        }
    },
    "required": ["entities", "topics"],
    "additionalProperties": False
}

response = openai.responses.create(
    model=deployment_name,
    input=[
        {"type": "message", "role": "system", "content": system_prompt},
        {"type": "message", "role": "user", "content": ticket_text}
    ],
    text={
        "format": {
            "type": "json_schema",
            "name": "ticket_extraction",
            "schema": extraction_schema,
            "strict": True
        }
    }
)

result = json.loads(response.output_text)

print("=== Entities ===")
for entity in result["entities"]:
    print(f"  [{entity['category']}] {entity['text']} ")

print("\n=== Topics ===")
for topic in result["topics"]:
    print(f"  - {topic}")