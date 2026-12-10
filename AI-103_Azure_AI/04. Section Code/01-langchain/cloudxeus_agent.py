###############################  MS Foundry API Key  ###############################
import os
from dotenv import load_dotenv
# Load variables from .env into os.environ
load_dotenv()
my_ms_gpt_6_luna_api_key = os.getenv("MS_GPT_6_LUNA_API_KEY")
if not my_ms_gpt_6_luna_api_key:
  raise ValueError("OPENAI_API_KEY was not found in .env or environment variables.")
#my_endpoint="https://ailearner-foundry-dev-eus-01.services.ai.azure.com/openai/v1"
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




from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langchain.agents import create_agent

# endpoint="https://foundry-dev-eus-01.services.ai.azure.com/openai/v1"
# deployment_name="gpt-5.4"
# api_key=""

endpoint=my_endpoint
deployment_name="gpt-6-luna"
api_key=my_ms_gpt_6_luna_api_key





model=ChatOpenAI(
    base_url=endpoint,
    api_key=api_key,
    model=deployment_name
)

@tool
def get_order_status(order_id: str) -> str:
    """Get the current status of a CloudXeus order by order ID."""
    orders = {
        "ORD-001": "Dispatched — arriving tomorrow.",
        "ORD-002": "Processing — not yet shipped.",
        "ORD-003": "Delivered on June 12, 2026.",
    }
    return orders.get(order_id, f"Order {order_id} not found.")

@tool
def get_inventory(product_id: str) -> str:
    """Check the available inventory for a CloudXeus product by product ID."""
    inventory = {
        "PRD-A1": "142 units in stock.",
        "PRD-B2": "0 units — out of stock.",
        "PRD-C3": "37 units in stock.",
    }
    return inventory.get(product_id, f"Product {product_id} not found.")

agent=create_agent(
    model=model,
    tools=[get_order_status,get_inventory],
    system_prompt="You are a helpful CloudXeus operations assistant. Use the available tools to answer questions accurately."

)

response=agent.invoke(
    {
    "messages": [{"role": "user", "content": "What is the status of order ORD-002 and how many units of PRD-A1 do we have?"}]
    }
)

#print(response["messages"][-1].content)
print(response["messages"][-1].content[0]["text"])
    # response["messages"][0]   -  User message
    # response["messages"][1]   -  Tool call
    # response["messages"][-1]  -  Final answer
    # response["messages"][-2]  -  Tool result
