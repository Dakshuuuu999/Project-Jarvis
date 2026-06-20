from openai import OpenAI
import os

client = OpenAI(
    api_key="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"
)

def ask_ai(question):

    response = client.chat.completions.create(
        model="gpt-5",
        messages=[
            {
                "role":"system",
                "content":"You are Jarvis, a helpful AI assistant."
            },
            {
                "role":"user",
                "content":question
            }
        ]
    )

    return response.choices[0].message.content
