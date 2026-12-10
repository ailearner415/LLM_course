###############################  MS Foundry API Key  ################################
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




# pip install -U microsoft-opentelemetry
# pip install "langchain-azure-ai[opentelemetry]"
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langchain.agents import create_agent
from langchain_azure_ai.callbacks.tracers import AzureAIOpenTelemetryTracer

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

# This service name helps separate this LangChain app
# from other apps sending telemetry to the same Application Insights resource.

OTEL_SERVICE_NAME = "cloudxeus-langchain-ops-agent"  
    # OpenTelemetry environment variable that set the service name for the application.

#appinsights_connection_string="InstrumentationKey=00e5ac0e-95d2-4963-b4b8-a004e991c70d;IngestionEndpoint=https://eastus2-3.in.applicationinsights.azure.com/;LiveEndpoint=https://eastus2.livediagnostics.monitor.azure.com/;ApplicationId=f88337e9-eda1-41bb-a22d-0819fd55d079"
appinsights_connection_string="InstrumentationKey=a9c33a09-e7dd-455e-bff7-d459ba451980;IngestionEndpoint=https://eastus2-3.in.applicationinsights.azure.com/;LiveEndpoint=https://eastus2.livediagnostics.monitor.azure.com/;ApplicationId=8e7f9b40-71f9-4276-b27e-c6b8ef024f1e"
    # Get application insights connection string
    #   1. portal.azure.com -> All resources 
    #                       -> Your Application Insights (ai-103-project-appinsights-1333)
    #                       -> Connection string


# Configure Microsoft OpenTelemetry for LangChain
tracer = AzureAIOpenTelemetryTracer(
    connection_string=appinsights_connection_string,
    name="CloudXeus LangChain Ops Agent",
    agent_id="cloudxeus-langchain-ops-agent",
    enable_content_recording=True,
        # true  - if you want the messae content and tool call content to be recorded in the trace.
        # false - if you don't want the message conent to be recorded in the trace.
)

agent = create_agent(
    model=model,
    tools=[get_order_status, get_inventory],
    system_prompt=(
        "You are a helpful CloudXeus operations assistant. "
        "Use the available tools to answer questions accurately."
    ),
).with_config(
    {"callbacks": [tracer]}
)


response = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": (
                    "What is the status of order ORD-002 and "
                    "how many units of PRD-A1 do we have?"
                ),
            }
        ]
    }
)

print(response["messages"][-1].content)