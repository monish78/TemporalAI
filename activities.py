from temporalio import activity
import ollama
import json

# Local Ollama model
MODEL = "qwen2.5:0.5b"

@activity.defn
async def research_topic(topic: str) -> str:
    activity.logger.info(f"Researching topic: {topic}")
    
    prompt = f"""
    You are a professional market researcher. 
    Analyze the following topic and provide 3 key trends or facts about it.
    Topic: {topic}
    Format your response as a concise bulleted list.
    """
    
    response = ollama.generate(model=MODEL, prompt=prompt)
    return response['response'].strip()

@activity.defn
async def write_post(research_data: str) -> str:
    activity.logger.info("Writing social media post...")
    
    prompt = f"""
    You are a creative social media manager.
    Using the following research data, write a compelling LinkedIn post:
    {research_data}
    
    Include relevant hashtags and an engaging tone.
    """
    
    response = ollama.generate(model=MODEL, prompt=prompt)
    return response['response'].strip()

@activity.defn
async def review_post(post_content: str) -> dict:
    activity.logger.info("Reviewing post content...")
    
    prompt = f"""
    You are a strict editorial reviewer.
    Review the following social media post:
    ---
    {post_content}
    ---
    
    Provide your review in JSON format with two keys:
    1. "score": An integer from 1 to 10 based on quality/engagement.
    2. "feedback": A brief sentence on how to improve if the score is below 8.
    
    ONLY return raw JSON.
    """
    
    response = ollama.generate(model=MODEL, prompt=prompt)
    raw_response = response['response'].strip()
    
    # Try to parse JSON, LLMs sometimes add markdown blocks
    if "```json" in raw_response:
        raw_response = raw_response.split("```json")[1].split("```")[0].strip()
    elif "```" in raw_response:
        raw_response = raw_response.split("```")[1].split("```")[0].strip()

    try:
        return json.loads(raw_response)
    except Exception as e:
        activity.logger.error(f"Failed to parse editor feedback: {e}. Raw: {raw_response}")
        # Fallback if LLM fails JSON
        return {"score": 7, "feedback": "Please ensure the tone is more professional."}
