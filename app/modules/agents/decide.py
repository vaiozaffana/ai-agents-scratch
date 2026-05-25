import json
from typing import Literal
from sqlmodel import SQLModel, Field

from app.utils.llm import get_model, get_openai_client

class AgentsDecision(SQLModel):
    action: Literal['search', 'answer'] = Field(
        description="Choose search when you want to search for information, and do answer when you want to provide an answer based on the information you have."
    )
    reason: str = Field(
        description="Provide a clear and concise reason for your choice. This will help in understanding the decision."
    )
    query: str = Field(
        description="If you chose search, provide the query you want to use for searching."
    )
    answer: str = Field(
        description="If you chose answer, provide the answer based on the information you have."
    )
    
def decide_next(prompt: str, search_history: list[dict]):
    context = json.dumps(search_history)
    
    openai_client = get_openai_client()
    model = get_model()
    
    response = openai_client.chat.completions.parse(
        model=model,
        messages=[
            {
                "role": "system",
                "content": """
                You are a simple web agent. Choose exactly one action:
                - search: when you want to search for information. Provide a query for searching.
                - answer: choose this when you want to provide an answer based on the information you have. Provide the answer in a clear and concise manner.
                
                You also need to tell the reason behind your choice. This will help in understanding your decision.
                You also need to provide the query if you choose search, and provide the answer if you choose answer.
                """
            },
            {
                "role": "user",
                "content": f"Prompt: {prompt}\nSearch History: {context}\n\nBased on the above information, decide whether to search for more information or to answer the question. Provide a clear and concise reason for your choice."
            }
        ],
        response_format=AgentsDecision,
    )
    
    parsed_response = response.choices[0].message.parsed
    if parsed_response is None:
        raise ValueError("Failed to parse the response from the LLM.")

    return parsed_response
    
    