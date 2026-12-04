###############################  MS API Key  #######################################
import os
from dotenv import load_dotenv
# Load variables from .env into os.environ
load_dotenv()
my_ms_gpt_6_luna_api_key = os.getenv("MS_GPT_6_LUNA_API_KEY")
if not my_ms_gpt_6_luna_api_key:
  raise ValueError("OPENAI_API_KEY was not found in .env or environment variables.")
# Code Block End - Finish getting OpenAI API key.
# You can reference api key using the following variable 
#            my_api_key
####################################################################################





# pip install langchain langchain-openai
from langchain_openai import ChatOpenAI

# endpoint="https://foundry-dev-eus-01.services.ai.azure.com/openai/v1"
# deployment_name="gpt-5.4"
# api_key=""




# To get your Endpoint and Key
#   ai.azure.com -> Models -> Click your model (gpt-6-luna) -> Click the Key icon
#        -> a. Copy the Endpoint and remove "api/projects/your-project/"  and remove "/responses" form URL.
#           b. Copy the api Key
endpoint="https://ailearner-foundry-dev-eus-01.services.ai.azure.com/openai/v1"
deployment_name="gpt-6-luna"
api_key=my_ms_gpt_6_luna_api_key


https://ailearner-foundry-dev-eus-01.services.ai.azure.com/api/projects/ai-103-project/openai/v1/responses


client=ChatOpenAI(
    base_url=endpoint,
    api_key=api_key,
    model=deployment_name
)

response=client.invoke("What are the three main benefits of using managed AI endpoints in the cloud?")
print(response.content)