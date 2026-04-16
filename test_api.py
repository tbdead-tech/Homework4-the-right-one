from openai import OpenAI

client = OpenAI()

prompts = [
    "Explain why did operation desert storm happened",
    "Give me the list of countries participated in the conflict",
    "Why did U.S got involved",
    "Which country fired the first shot"
]

for i, prompt in enumerate(prompts):
    print(f"\n--- Prompt {i+1} ---")
    print("Input:", prompt)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    print("Output:")
    print(response.choices[0].message.content)