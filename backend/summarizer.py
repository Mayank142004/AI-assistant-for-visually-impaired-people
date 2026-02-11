import ollama
import json
from config import OLLAMA_MODEL

def summarize(clean_text: str) -> dict:
    """
    Sends cleaned text to Ollama for summarization.
    Returns a dictionary with the summary.
    """
    if not clean_text or len(clean_text.strip()) < 5:
        return {"summary": "No readable text found on the image."}

    system_prompt = (
        "You are an assistant for visually impaired people. "
        "Summarize the following product label text. "
        "Use simple, spoken-friendly sentences. "
        "Focus on: product name, product type, key info (ingredients, expiry, usage, warnings). "
        "If critical info is missing, say: 'Some details are unclear on the label.' "
        "Return strictly JSON format: {\"summary\": \"...\"}."
        "Do NOT hallucinate text not present."
    )

    try:
        response = ollama.chat(model=OLLAMA_MODEL, messages=[
            {
                'role': 'system',
                'content': system_prompt,
            },
            {
                'role': 'user',
                'content': clean_text,
            },
        ])

        content = response['message']['content']
        
        # Simple extraction of JSON if model adds fluff around it
        # Try to find { ... }
        start = content.find('{')
        end = content.rfind('}')
        if start != -1 and end != -1:
            json_str = content[start:end+1]
            return json.loads(json_str)
        else:
            # Fallback if valid JSON not found
            return {"summary": content.strip()}

    except Exception as e:
        return {"summary": f"Error generating summary: {str(e)}"}

if __name__ == "__main__":
    sample_text = "TOMATO KETCHUP. Ingredients: Tomatoes, Sugar, Salt. Best before 12/2025."
    print(summarize(sample_text))
