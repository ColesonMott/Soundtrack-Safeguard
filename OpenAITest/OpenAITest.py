from openai import OpenAI

OPENAI_API_KEY = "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"
client = OpenAI(api_key=OPENAI_API_KEY)

def get_user_input():
    inputted_song = input("Please enter the song you would like to check: ")
    inputted_artist = input("Please enter the artist of the song: ")
    return f"'{inputted_song}' by {inputted_artist}"

def check_song_explicitness(user_input):
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "system",
                "content": "Determine if songs are explicit in meaning/words. if no artist choose most popular. respond Yes/No\n"
            }, 
            {
                "role": "user",
                "content": user_input
            }
        ],
        temperature=0,
        max_tokens=100,
        top_p=1,
        frequency_penalty=0,
        presence_penalty=0,
        response_format={
            "type": "text"
        }
    )
    return response.choices[0].message.content

def main():
    user_input = get_user_input()
    result = check_song_explicitness(user_input)
    print(result)

if __name__ == "__main__":
    main()