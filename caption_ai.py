from openai import OpenAI

# Add your API key here
client = OpenAI(api_key="YOUR_API_KEY")

def generate_caption(topic):
    prompt = f"""
You are a social media expert.

Write a viral Instagram caption about: {topic}

Include:
- Engaging hook
- Short caption
- 5-8 trending hashtags
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are an expert Instagram growth strategist."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content


if __name__ == "__main__":
    topic = input("Enter your topic: ")

    caption = generate_caption(topic)

    print("\nGenerated Caption:\n")
    print(caption)