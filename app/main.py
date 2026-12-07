from app.routes.followup import router as followup_router
from app.routes.analysis import router as analysis_router
from app.routes.chat import router as chat_router
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Startup Validator API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Startup Validator Backend is running"}

@app.get("/health")
def health_check():
    return {"success": True, "status": "healthy"}
app.include_router(chat_router, prefix="/api/chat", tags=["Chat"])
app.include_router(analysis_router, prefix="/api/analysis", tags=["Analysis"])
app.include_router(followup_router, prefix="/api/followup", tags=["Follow-up Chat"])