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

my_azure_speech_endpoint = os.getenv("MS_AZURE_SPEECH_ENDPOINT") # Use Foundry API Key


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
#            
#            my_azure_speech_endpoint      # Use Foundry API KEY (my_foundry_api_key)
#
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






# pip install azure.cognitiveservices.speech
import azure.cognitiveservices.speech as speechsdk
import time

# endpoint="https://foundry-dev-eus-01.cognitiveservices.azure.com/"
# api_key=""

# speech_config=speechsdk.SpeechConfig(
#     subscription=api_key,
#     endpoint=endpoint
# )


speech_config=speechsdk.SpeechConfig(
    subscription=my_foundry_api_key,    # Note that Azure Speech use same API as Foundry Resource API
    endpoint=my_azure_speech_endpoint   # Using Azure Speech endpoint
)






audio_config=speechsdk.audio.AudioConfig(use_default_microphone=True)
speech_recognizer=speechsdk.SpeechRecognizer(speech_config=speech_config,audio_config=audio_config)

done = False

def stop_cb(evt):
    speech_recognizer.stop_continuous_recognition()
    global done
    done = True

speech_recognizer.recognized.connect(lambda evt: print(evt.result.text))
speech_recognizer.session_stopped.connect(stop_cb)
speech_recognizer.canceled.connect(stop_cb)

speech_recognizer.start_continuous_recognition()
# while not done:
#     time.sleep(0.5)


try:
    while not done:
        time.sleep(0.5)

except KeyboardInterrupt:
    print("\nCtrl+C received.")

finally:
    print("Stopping recognition...")
    speech_recognizer.stop_continuous_recognition()
