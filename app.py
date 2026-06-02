from fastapi import FastAPI
from database import Base, engine

# Import routers from both sets
from routes import wallet, calls, chats, contact, faq, policy, account
from routes import profile, transactions, settings
from routes import language
from routes import rating
from routes import share

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI()

# Include routers from app.routes
app.include_router(wallet.router)
app.include_router(calls.router)
app.include_router(chats.router)
app.include_router(contact.router)
app.include_router(faq.router)
app.include_router(policy.router)
app.include_router(account.router)

# Include routers from routes

app.include_router(profile.router)
app.include_router(transactions.router)
app.include_router(settings.router)
app.include_router(language.router)
app.include_router(rating.router)
app.include_router(share.router)

# Root endpoint
@app.get("/")
def home():
    return {"message": "API Running"}
