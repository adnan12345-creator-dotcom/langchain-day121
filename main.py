
from langchain_core.language_models.fake_chat_models import FakeListChatModel

# Create a fake chat model
model = FakeListChatModel(
    responses=["Hello! I am your practice chatbot."]
)

# Send a message
response = model.invoke("Hello")

# Print response
print(response.content)
