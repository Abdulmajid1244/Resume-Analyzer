import os
from openai import OpenAI
client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key="token here",
)




def generate_resume_suggestions(resume_text, missing_skills):
#This is the prompt for analyser



#     completion = client.chat.completions.create(
#     model="deepseek-ai/DeepSeek-V4-Pro:novita",
#     messages=[
#         {
#             "role": "user",
#             "content": f"""
# You are an ATS optimization assistant.

# Analyze the resume and provide improvement suggestions.

# Resume Content:
# {resume_text}

# Missing Skills:
# {missing_skills}

# Provide concise, practical, professional suggestions.
# """
#         }
#     ],
# )
#this is the prompt for multiple
    completion = client.chat.completions.create(
    model="deepseek-ai/DeepSeek-V4-Pro:novita",
    messages=[
        {
            "role": "user",
            "content": f"""
You are an ATS optimization assistant.

Analyze the resume and provide improvement suggestions.

Resume Content:
{resume_text}

Missing Skills:
{missing_skills}

Provide concise, practical, professional suggestions.
"""
        }
    ],
)

    return completion.choices[0].message.content

    