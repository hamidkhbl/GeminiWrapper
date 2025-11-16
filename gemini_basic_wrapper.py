
import os
import sys
import time
import re
import google.generativeai as genai

def send_prompt(prompt: str, api_key: str, model: str = None, max_retries: int = 3) -> str:
    """
    Send a prompt to Gemini API and return the response.
    
    Args:
        prompt: The prompt text to send to Gemini
        api_key: The Gemini API key
        model: The model name (default: "gemini-2.5-flash")
        max_retries: Maximum number of retry attempts
    
    Returns:
        The response text from Gemini
    """
    if model is None:
        model = "gemini-2.5-flash"
    
    # Configure the API
    genai.configure(api_key=api_key)
    
    # Create the model instance
    model_instance = genai.GenerativeModel(model)
    
    # Retry logic
    for attempt in range(max_retries):
        try:
            # Generate content
            response = model_instance.generate_content(prompt)
            return response.text
        except Exception as e:
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt  # Exponential backoff
                print(f"Error on attempt {attempt + 1}: {str(e)}. Retrying in {wait_time} seconds...")
                time.sleep(wait_time)
            else:
                raise Exception(f"Failed after {max_retries} attempts: {str(e)}")
    
    return ""

def prompt_gemini(prompt: str, api_key: str = None, model: str = None, max_retries: int = 3) -> str:
    """
    Prompt Gemini API and return the response.
    
    Args:
        prompt: The prompt text to send to Gemini
        api_key: The Gemini API key (optional, can use GEMINI_API_KEY env var)
        model: The model name (optional, default: "gemini-2.5-flash")
        max_retries: Maximum number of retry attempts (default: 3)
    
    Returns:
        The response text from Gemini
    """
    if api_key is None:
        api_key = os.getenv("GEMINI_API_KEY")
        if api_key is None:
            raise ValueError(
                "API key not provided. Either pass it as a parameter or set GEMINI_API_KEY environment variable."
            )
    return send_prompt(prompt, api_key, model, max_retries)

if __name__ == "__main__":
    question = "categorize the following adjectives, only give me the category no extra text: isolation, isolating, isolated"
    response = prompt_gemini(question, None, "gemini-2.5-flash", 3) 
    print(response)
    print(f"Question: {question}")
    print(f"Response: {response}")