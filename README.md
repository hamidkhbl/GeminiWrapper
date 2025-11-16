# Gemini Wrapper

A simple Python wrapper for sending prompts to Google's Gemini API with built-in retry logic and error handling.

## Features

- 🚀 Simple interface for interacting with Gemini API
- 🔄 Automatic retry mechanism with exponential backoff
- 🔑 Flexible API key management (parameter or environment variable)
- 🎯 Support for multiple Gemini models
- ⚡ Error handling and logging

## Installation

1. Clone or download this repository

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Getting Your API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy your API key

## Usage

### Basic Usage

The simplest way to use the wrapper is to set your API key as an environment variable:

```bash
export GEMINI_API_KEY="your-api-key-here"
```

Then in your Python code:

```python
from gemini_basic_wrapper import prompt_gemini

response = prompt_gemini("What is the capital of France?")
print(response)
```

### With API Key as Parameter

You can also pass the API key directly:

```python
from gemini_basic_wrapper import prompt_gemini

response = prompt_gemini(
    "Explain quantum computing in simple terms",
    api_key="your-api-key-here"
)
print(response)
```

### Using Different Models

Specify a different Gemini model:

```python
from gemini_basic_wrapper import prompt_gemini

response = prompt_gemini(
    "Write a short story about a robot",
    api_key="your-api-key-here",
    model="gemini-1.5-pro"  # or "gemini-1.5-flash", "gemini-pro", etc.
)
print(response)
```

### Custom Retry Settings

Adjust the number of retry attempts:

```python
from gemini_basic_wrapper import prompt_gemini

response = prompt_gemini(
    "Your prompt here",
    api_key="your-api-key-here",
    max_retries=5  # Will retry up to 5 times on failure
)
print(response)
```

## API Reference

### `prompt_gemini(prompt, api_key=None, model=None, max_retries=3)`

Main function to send a prompt to Gemini API.

**Parameters:**
- `prompt` (str, required): The text prompt to send to Gemini
- `api_key` (str, optional): Your Gemini API key. If not provided, will look for `GEMINI_API_KEY` environment variable
- `model` (str, optional): The Gemini model to use. Defaults to `"gemini-2.5-flash"`. Common options:
  - `"gemini-2.5-flash"` (default)
  - `"gemini-pro"`
  - `"gemini-1.5-pro"`
  - `"gemini-1.5-flash"`
- `max_retries` (int, optional): Maximum number of retry attempts on failure. Defaults to `3`

**Returns:**
- `str`: The response text from Gemini

**Raises:**
- `ValueError`: If API key is not provided and not found in environment variables
- `Exception`: If all retry attempts fail

### `send_prompt(prompt, api_key, model=None, max_retries=3)`

Lower-level function that handles the actual API call. Used internally by `prompt_gemini`.

**Parameters:**
- `prompt` (str, required): The text prompt to send to Gemini
- `api_key` (str, required): Your Gemini API key
- `model` (str, optional): The Gemini model to use. Defaults to `"gemini-2.5-flash"`
- `max_retries` (int, optional): Maximum number of retry attempts. Defaults to `3`

**Returns:**
- `str`: The response text from Gemini

## Examples

### Example 1: Simple Question

```python
from gemini_basic_wrapper import prompt_gemini

response = prompt_gemini("What is Python?")
print(response)
```

### Example 2: Code Generation

```python
from gemini_basic_wrapper import prompt_gemini

prompt = """
Write a Python function that calculates the factorial of a number.
Include error handling for negative numbers.
"""

response = prompt_gemini(prompt, model="gemini-1.5-pro")
print(response)
```

### Example 3: Error Handling

```python
from gemini_basic_wrapper import prompt_gemini

try:
    response = prompt_gemini("Your prompt here")
    print(response)
except ValueError as e:
    print(f"Configuration error: {e}")
except Exception as e:
    print(f"API error: {e}")
```

## Running the Example

The file includes a test example that you can run directly:

```bash
python gemini_basic_wrapper.py
```

Make sure to update the API key in the `__main__` block or set the `GEMINI_API_KEY` environment variable.

## Error Handling

The wrapper includes automatic retry logic with exponential backoff:
- On failure, it waits 1 second before the first retry
- Then 2 seconds before the second retry
- Then 4 seconds before the third retry (if max_retries >= 3)
- And so on...

This helps handle temporary network issues or rate limiting.

## Requirements

- Python 3.7+
- `google-generativeai` library (see `requirements.txt`)

## License

This is a simple wrapper utility. Make sure to comply with Google's Gemini API terms of service when using this code.

## Troubleshooting

### "API key not provided" Error
- Make sure you've set the `GEMINI_API_KEY` environment variable, or
- Pass the `api_key` parameter directly to the function

### "Failed after X attempts" Error
- Check your internet connection
- Verify your API key is valid
- Check if you've exceeded your API quota
- Try using a different model

### Import Errors
- Make sure you've installed the requirements: `pip install -r requirements.txt`
- Verify you're using Python 3.7 or higher

