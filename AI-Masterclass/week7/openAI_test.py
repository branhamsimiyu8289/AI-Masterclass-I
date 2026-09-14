class FakeMessage:
    content = "Test response: aim for at least 8 hours of sleep and take a 30-minute walk tomorrow."


class FakeChoice:
    message = FakeMessage()


class FakeResponse:
    choices = [FakeChoice()]


class FakeCompletions:
    @staticmethod
    def create(model, messages):
        return FakeResponse()


class FakeChat:
    completions = FakeCompletions()


class FakeOpenAI:
    chat = FakeChat()


client = FakeOpenAI()

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are a direct, no-nonsense fitness coach."},
        {"role": "user", "content": "James slept 6 hours and hit 7800 steps. What should he do tomorrow?"},
    ],
)

reply = response.choices[0].message.content
print(reply)