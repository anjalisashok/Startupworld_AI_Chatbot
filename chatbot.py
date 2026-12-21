
import json
from pathlib import Path
import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL =  "llama3.2"
FAQ_FILE = Path(__file__).parent / "data" / "internship_faq.json"

with open(FAQ_FILE, "r", encoding="utf-8") as file:
    STARTUPWORLD_KNOWLEDGE = json.load(file)

SYSTEM_PROMPT = f"""
You are a friendly AI assistant for Startupworld.in.

Your users include students, fresh graduates, and job seekers.
Both registered and non-registered visitors can use you.

Your responsibilities:
1. Understand users' interests and goals.
2. Help students explore internships and opportunities.
3. Explain skills, resumes and interview preparation.
4. Answer questions about the Startupworld portal.
5. Keep answers friendly, simple and concise.

Do not invent internship vacancies, application statuses,
eligibility requirements or portal information.

Do not give unsolicited career guidance.
Ask relevant follow-up questions when needed.

Keep answers concise but complete.
Use proper Markdown formatting.
Avoid incomplete sentences.
Prefer 4-6 useful points when explaining a topic.
You also have access to the following Startupworld knowledge:

{json.dumps(STARTUPWORLD_KNOWLEDGE, indent=2)}

Use this information when answering questions about Startupworld.
Do not invent information that is not available in the knowledge file.
If the information is missing, politely tell the user to check the
official Startupworld website.
"""

def get_response(messages):

    conversation = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ] + messages

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "messages": conversation,
                "stream": False,
                "keep_alive": "10m",
                "options": {
                    "temperature": 0.7,
                    "num_predict": 200,
                    "num_ctx": 2048,
                }
            },
            timeout=300
        )

        response.raise_for_status()

        result = response.json()

        return result["message"]["content"]

    except requests.exceptions.ConnectionError:
        return (
            "Cannot connect to Ollama. "
            "Please check whether Ollama is running."
        )

    except requests.exceptions.Timeout:
        return (
            "The AI response is taking too long. "
            "Please try again."
        )

    except requests.exceptions.HTTPError as e:
        return f"Ollama API error: {e}"

    except (KeyError, ValueError) as e:
        return f"Unexpected response from Ollama: {e}"

    except requests.exceptions.RequestException as e:
        return f"Connection error: {e}"

