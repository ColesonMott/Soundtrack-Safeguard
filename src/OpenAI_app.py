from openai import OpenAI

OPENAI_API_KEY = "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"
client = OpenAI(api_key=OPENAI_API_KEY)

def get_user_input():
    track = input("Song name: ")
    artist = input("Artist: ")
    if artist == "":
        artist = "most popular"
    return [track, artist]

def check_song_explicitness(user_input) -> bool:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "Determine if songs are explicit in meaning/words/innuendos/etc or is controversial. if no artist choose most popular. respond Yes/No\n"
            }, 
            {
                "role": "user",
                "content": user_input[0] + " by " + user_input[1]
            }
        ],
        temperature=0,
        max_tokens=100,
        top_p=1,
        frequency_penalty=0,
        presence_penalty=0,
        response_format={
            "type": "text"
        },
        store=True
    )
    return response.choices[0].message.content == "Yes"