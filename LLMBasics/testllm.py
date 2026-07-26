
import ollama
import json
import time

DEFAULT_MODEL = "llama3"

def send_completion_request(prompt, model=DEFAULT_MODEL, temperature=0.7, max_tokens=300):
    """
    Sends a completion request to the specified model with the given prompt.
    
    Args:
        model (str): The name of the model to use for completion.
        prompt (str): The input prompt for the model.
        max_tokens (int): The maximum number of tokens to generate in the response.
        temperature (float): The temperature for sampling.
    Returns:
        str: The generated completion text from the model.
    """
    try:
        response = ollama.chat(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            options={"temperature": temperature, "num_predict": max_tokens}
        )
        return response['message']['content']
    except Exception as e:
        print(f"Error during completion request: {e}")
        return None

#------------------------------------------------------------------
# Few shot classification
#------------------------------------------------------------------
few_shot_template = """
You are a helpful assistant that classifies the sentiment of a given text as either "positive", "negative", or "neutral".
Here are some examples:
Text: "I love this product! It works great."
Sentiment: positive
Text: "This is the worst experience I've ever had."
Sentiment: negative
Text: "The movie was okay, not the best but not the worst."
Sentiment: neutral
Now, classify the sentiment of the following text:
Text: "{text}"
Sentiment:
"""

def classify_sentiment(text):
    """
    Classifies the sentiment of the given text using few-shot learning.
    
    Args:
        text (str): The input text to classify.
        
    Returns:
        str: The classified sentiment ("positive", "negative", or "neutral").
    """
    prompt = few_shot_template.format(text=text)
    completion = send_completion_request(prompt)
    
    if completion:
        # Extract the sentiment from the model's response
        sentiment = completion.strip().split('\n')[-1].strip()
        return sentiment
    else:
        return "Error: Unable to classify sentiment."

#------------------------------------------------------------------
# Demo
#------------------------------------------------------------------
if __name__ == "__main__":
    test_texts = [
        "I absolutely love this! It's fantastic.",
        "This is the worst service I've ever received.",
        "The experience was okay, nothing special."
    ]
    
    for text in test_texts:
        sentiment = classify_sentiment(text)
        print(f"Text: \"{text}\" | Classified Sentiment: {sentiment}")

