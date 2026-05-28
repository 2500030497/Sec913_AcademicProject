from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

# FRONTEND CONNECTION
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# SPRING BOOT BACKEND URL
SPRING_BOOT_URL = "http://localhost:8081"


# =========================
# AUTH APIs
# =========================

@app.post("/authservice/signup")
async def signup(request: Request):

    body = await request.json()

    response = requests.post(
        f"{SPRING_BOOT_URL}/auth/signup",
        json=body
    )

    return response.json()


@app.post("/authservice/signin")
async def signin(request: Request):

    body = await request.json()

    response = requests.post(
        f"{SPRING_BOOT_URL}/auth/login",
        json=body
    )

    return response.json()


# =========================
# USER APIs
# =========================

@app.get("/users")
def get_users():

    response = requests.get(
        f"{SPRING_BOOT_URL}/users"
    )

    return response.json()


@app.get("/users/{id}")
def get_user(id: int):

    response = requests.get(
        f"{SPRING_BOOT_URL}/users/{id}"
    )

    return response.json()


# =========================
# TRANSACTION APIs
# =========================

@app.get("/transactions")
def get_transactions():

    response = requests.get(
        f"{SPRING_BOOT_URL}/transactions"
    )

    return response.json()


@app.post("/transactions")
async def add_transaction(request: Request):

    body = await request.json()

    response = requests.post(
        f"{SPRING_BOOT_URL}/transactions",
        json=body
    )

    return response.json()


@app.put("/transactions/{id}")
async def update_transaction(id: int, request: Request):

    body = await request.json()

    response = requests.put(
        f"{SPRING_BOOT_URL}/transactions/{id}",
        json=body
    )

    return response.json()


@app.delete("/transactions/{id}")
def delete_transaction(id: int):

    response = requests.delete(
        f"{SPRING_BOOT_URL}/transactions/{id}"
    )

    return response.json()


# =========================
# BUDGET APIs
# =========================

@app.get("/budgets")
def get_budgets():

    response = requests.get(
        f"{SPRING_BOOT_URL}/budgets"
    )

    return response.json()


@app.post("/budgets")
async def create_budget(request: Request):

    body = await request.json()

    response = requests.post(
        f"{SPRING_BOOT_URL}/budgets",
        json=body
    )

    return response.json()


@app.put("/budgets/{id}")
async def update_budget(id: int, request: Request):

    body = await request.json()

    response = requests.put(
        f"{SPRING_BOOT_URL}/budgets/{id}",
        json=body
    )

    return response.json()


# =========================
# MANAGER APIs
# =========================

@app.get("/manager/users")
def manager_users():

    response = requests.get(
        f"{SPRING_BOOT_URL}/manager/users"
    )

    return response.json()


@app.put("/manager/suspend/{id}")
def suspend_user(id: int):

    response = requests.put(
        f"{SPRING_BOOT_URL}/manager/suspend/{id}"
    )

    return response.json()


@app.put("/manager/activate/{id}")
def activate_user(id: int):

    response = requests.put(
        f"{SPRING_BOOT_URL}/manager/activate/{id}"
    )

    return response.json()


@app.put("/manager/reset-budget/{id}")
def reset_budget(id: int):

    response = requests.put(
        f"{SPRING_BOOT_URL}/manager/reset-budget/{id}"
    )

    return response.json()


# =========================
# REPORT APIs
# =========================
# =========================
# FINANCIAL PROFILE APIs
# =========================

@app.post("/financial/save")
async def save_financial_profile(request: Request):

    body = await request.json()

    response = requests.post(
        f"{SPRING_BOOT_URL}/financial/save",
        json=body
    )

    return response.json()


@app.get("/financial/{user_id}")
def get_financial_profile(user_id: int):

    response = requests.get(
        f"{SPRING_BOOT_URL}/financial/{user_id}"
    )

    return response.json()
# =========================
# REPORT APIs
# =========================

@app.get("/reports")
def get_reports():

    response = requests.get(
        f"{SPRING_BOOT_URL}/reports"
    )

    return response.json()


# =========================
# FINANCIAL PROFILE APIs
# =========================

@app.post("/financial/save")
async def save_financial_profile(request: Request):

    body = await request.json()

    response = requests.post(
        f"{SPRING_BOOT_URL}/financial/save",
        json=body
    )

    return response.json()


@app.get("/financial/{user_id}")
def get_financial_profile(user_id: int):

    response = requests.get(
        f"{SPRING_BOOT_URL}/financial/{user_id}"
    )

    return response.json()
