
import os

from dotenv import load_dotenv
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel

from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.output_parsers import StrOutputParser

# STEP 1: Load environment variables
load_dotenv()

# STEP 2: Get API Key from .env file
API_KEY = os.getenv("API_KEY")

if not API_KEY:
    raise RuntimeError("API_KEY is not configured")

# STEP 3: Create FastAPI application
app = FastAPI(
    title="LangChain Chatbot API",
    description="My first deployed LangChain application",
    version="1.0.0"
)

# STEP 4: Setup Bearer Authentication
security = HTTPBearer()

def verify_api_key(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    if credentials.credentials != API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API Key"
        )

    return credentials.credentials

# STEP 5: Create request model
class ChatRequest(BaseModel):
    message: str

# STEP 6: Create Fake Chat Model
model = FakeListChatModel(
    responses=["Hello! I am your practice chatbot."]
)

parser = StrOutputParser()

# STEP 7: Home endpoint
@app.get("/")
def home():
    return {
        "message": "LangChain Chatbot API is running"
    }

# STEP 8: Protected Chat endpoint
@app.post("/chat")
def chat(
    request: ChatRequest,
    api_key: str = Depends(verify_api_key)
):

    ai_response = model.invoke(request.message)
    
    response = parser.invoke(ai_response)

    return {
        "user_message": request.message,
        "bot_response": response
    }