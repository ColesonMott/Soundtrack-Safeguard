import openai

# Set up your OpenAI API key
openai.api_key = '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'

def get_chatgpt_response(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=150
    )
    return response.choices[0].message['content'].strip()

if __name__ == "__main__":
    user_prompt = input("Enter your prompt for ChatGPT: ")
    response = get_chatgpt_response(user_prompt)
    print("ChatGPT response:", response)