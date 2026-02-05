from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime, timedelta
import jwt
from passlib.context import CryptContext
import sqlite3
import os

# Initialize FastAPI app
app = FastAPI(title="Todo API", version="1.0.0")

# Add CORS middleware to allow requests from frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001", "http://localhost:3006"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# JWT settings
SECRET_KEY = "your-secret-key-change-in-production"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Database initialization
DATABASE_PATH = "todo_app.db"

def init_db():
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Create users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # Create tasks table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            completed BOOLEAN DEFAULT 0,
            user_id INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')

    conn.commit()
    conn.close()

# Pydantic models
class UserBase(BaseModel):
    name: str
    email: str

class UserCreate(UserBase):
    password: str

class UserLogin(BaseModel):
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    created_at: datetime

class Token(BaseModel):
    token: str
    user: UserResponse

class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None

class TaskCreate(TaskBase):
    pass

class TaskUpdate(TaskBase):
    completed: Optional[bool] = None

class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    completed: bool
    user_id: int
    created_at: datetime
    updated_at: datetime

# Helper functions
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def decode_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: int = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Could not validate credentials")
        return user_id
    except jwt.JWTError:
        raise HTTPException(status_code=401, detail="Could not validate credentials")

def get_current_user(token: str = None):
    if not token:
        raise HTTPException(status_code=401, detail="Not authenticated")

    # Remove "Bearer " prefix if present
    if token.startswith("Bearer "):
        token = token[7:]

    user_id = decode_token(token)
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, email, created_at FROM users WHERE id = ?", (user_id,))
    user_row = cursor.fetchone()
    conn.close()

    if user_row is None:
        raise HTTPException(status_code=401, detail="User not found")

    return UserResponse(
        id=user_row[0],
        name=user_row[1],
        email=user_row[2],
        created_at=user_row[3]
    )

# Initialize database
init_db()

# Authentication routes
@app.post("/api/auth/login", response_model=Token)
async def login(credentials: UserLogin):
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT id, name, email, password FROM users WHERE email = ?", (credentials.email,))
    user_row = cursor.fetchone()
    conn.close()

    if user_row is None or not verify_password(credentials.password, user_row[3]):
        raise HTTPException(status_code=401, detail="Incorrect email or password")

    token_data = {"sub": str(user_row[0])}
    token = create_access_token(data=token_data)

    user_response = UserResponse(
        id=user_row[0],
        name=user_row[1],
        email=user_row[2],
        created_at=user_row[3] if len(user_row) > 3 else datetime.now()
    )

    return {"token": token, "user": user_response}


@app.post("/api/auth/register", response_model=Token)
async def register(user_data: UserCreate):
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Check if user already exists
    cursor.execute("SELECT id FROM users WHERE email = ?", (user_data.email,))
    existing_user = cursor.fetchone()

    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    # Hash password and create user
    hashed_password = get_password_hash(user_data.password)
    cursor.execute(
        "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
        (user_data.name, user_data.email, hashed_password)
    )
    user_id = cursor.lastrowid

    conn.commit()
    conn.close()

    # Create token for new user
    token_data = {"sub": str(user_id)}
    token = create_access_token(data=token_data)

    user_response = UserResponse(
        id=user_id,
        name=user_data.name,
        email=user_data.email,
        created_at=datetime.now()
    )

    return {"token": token, "user": user_response}


# Task routes
@app.get("/api/tasks", response_model=List[TaskResponse])
async def get_tasks(token: str = None):
    user = get_current_user(token)

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, title, description, completed, user_id, created_at, updated_at FROM tasks WHERE user_id = ? ORDER BY created_at DESC",
        (user.id,)
    )
    tasks_rows = cursor.fetchall()
    conn.close()

    tasks = []
    for row in tasks_rows:
        task = TaskResponse(
            id=row[0],
            title=row[1],
            description=row[2],
            completed=bool(row[3]),
            user_id=row[4],
            created_at=row[5],
            updated_at=row[6]
        )
        tasks.append(task)

    return tasks


@app.post("/api/tasks", response_model=TaskResponse)
async def create_task(task_data: TaskCreate, token: str = None):
    user = get_current_user(token)

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO tasks (title, description, user_id) VALUES (?, ?, ?)",
        (task_data.title, task_data.description, user.id)
    )
    task_id = cursor.lastrowid

    cursor.execute(
        "SELECT id, title, description, completed, user_id, created_at, updated_at FROM tasks WHERE id = ?",
        (task_id,)
    )
    task_row = cursor.fetchone()
    conn.close()

    if task_row is None:
        raise HTTPException(status_code=404, detail="Task not found after creation")

    task = TaskResponse(
        id=task_row[0],
        title=task_row[1],
        description=task_row[2],
        completed=bool(task_row[3]),
        user_id=task_row[4],
        created_at=task_row[5],
        updated_at=task_row[6]
    )

    return task


@app.put("/api/tasks/{task_id}", response_model=TaskResponse)
async def update_task(task_id: int, task_data: TaskUpdate, token: str = None):
    user = get_current_user(token)

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Verify task belongs to user
    cursor.execute(
        "SELECT id FROM tasks WHERE id = ? AND user_id = ?",
        (task_id, user.id)
    )
    task_row = cursor.fetchone()

    if not task_row:
        raise HTTPException(status_code=404, detail="Task not found")

    # Update the task
    update_fields = []
    params = []

    if task_data.title is not None:
        update_fields.append("title = ?")
        params.append(task_data.title)

    if task_data.description is not None:
        update_fields.append("description = ?")
        params.append(task_data.description)

    if task_data.completed is not None:
        update_fields.append("completed = ?")
        params.append(int(task_data.completed))

    update_fields.append("updated_at = ?")
    params.append(datetime.now())
    params.append(task_id)

    cursor.execute(
        f"UPDATE tasks SET {', '.join(update_fields)} WHERE id = ?",
        params
    )

    cursor.execute(
        "SELECT id, title, description, completed, user_id, created_at, updated_at FROM tasks WHERE id = ?",
        (task_id,)
    )
    updated_task_row = cursor.fetchone()
    conn.close()

    if updated_task_row is None:
        raise HTTPException(status_code=404, detail="Task not found after update")

    updated_task = TaskResponse(
        id=updated_task_row[0],
        title=updated_task_row[1],
        description=updated_task_row[2],
        completed=bool(updated_task_row[3]),
        user_id=updated_task_row[4],
        created_at=updated_task_row[5],
        updated_at=updated_task_row[6]
    )

    return updated_task


@app.delete("/api/tasks/{task_id}")
async def delete_task(task_id: int, token: str = None):
    user = get_current_user(token)

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Verify task belongs to user and delete
    cursor.execute(
        "DELETE FROM tasks WHERE id = ? AND user_id = ?",
        (task_id, user.id)
    )

    if cursor.rowcount == 0:
        conn.close()
        raise HTTPException(status_code=404, detail="Task not found")

    conn.commit()
    conn.close()

    return {"success": True}


# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)