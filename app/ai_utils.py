import requests

GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"
API_KEY = "AIzaSyAnyqd5gOSsJdMCkRZPJAPDzcpBBKWG2_Q" 

def summarize_feedback(feedback_text: str) -> str:
    try:
        payload = {
            "contents": [
                {
                    "parts": [
                        {"text": f"Summarize the following feedback: '{feedback_text}'"}
                    ]
                }
            ]
        }
        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }
        response = requests.post(GEMINI_API_URL, json=payload, headers=headers)
        if response.status_code == 200:
            return response.json().get("content", {}).get("parts", [{}])[0].get("text", "")
        else:
            return f"Error {response.status_code}: {response.text}"
    except requests.RequestException as e:
        return f"Request failed: {str(e)}"
