import os
import re

from dotenv import load_dotenv
from ibm_watsonx_ai import Credentials
from ibm_watsonx_ai.foundation_models import ModelInference

# Load .env
load_dotenv()

API_KEY = os.getenv("IBM_API_KEY")
PROJECT_ID = os.getenv("IBM_PROJECT_ID")
URL = os.getenv("IBM_URL")

credentials = Credentials(url=URL, api_key=API_KEY)

parameters = {
    "decoding_method": "greedy",
    "max_new_tokens": 1200,
    "temperature": 0.3,
}

model = ModelInference(
    model_id="ibm/granite-4-h-small",
    credentials=credentials,
    project_id=PROJECT_ID,
    params=parameters,
)


def ask_granite(prompt):

    try:

        response = model.generate_text(prompt=prompt)

        # Remove everything before Question 1
        match = re.search(r"\n\s*1\.", response)

        if match:
            response = response[match.start() :]

        return response.strip()

    except Exception as e:

        return f"Error: {e}"
