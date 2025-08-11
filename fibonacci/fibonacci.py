from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, conint

MAX_FIBONACCI_LENGTH = 1000

def fibonacci_gen(n: int):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

class FibonacciRequest(BaseModel):
    fibonacci_length: conint(gt=0, le=MAX_FIBONACCI_LENGTH)

app = FastAPI(
    title="Cloud Run Fibonacci API (FastAPI)",
    description="POST JSON {'fibonacci_length': int} and get Fibonacci sequence.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins; for production, specify your domain(s)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.middleware("http")
async def set_json_content_type(request: Request, call_next):
    response = await call_next(request)
    response.headers["Content-Type"] = "application/json"
    return response

@app.post("/fibonacci")
async def fibonacci_endpoint(body: FibonacciRequest):
    sequence = list(fibonacci_gen(body.fibonacci_length))
    return JSONResponse(
        status_code=200,
        content={"total": body.fibonacci_length, "sequence": sequence},
        headers={"Content-Type": "application/json"}
    )

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.get("/")
async def root():
    return {"message": "Fibonacci API up", "docs": "/docs", "post_fibonacci": "/fibonacci"}

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": exc.detail},
        headers={"Content-Type": "application/json"}
    )

def fastapi_entrypoint():
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)

__all__ = ["app", "fastapi_entrypoint"]

if __name__ == "__main__":
    fastapi_entrypoint()