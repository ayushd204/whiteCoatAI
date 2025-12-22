# WhiteCoatAI - a medical assistant !

A medical chatbot built with LangGraph, FastAPI, and Next.js. The assistant has the ability to schedule, list & cancel appointments for the user along with gmail confirmation. Along with it, it can dig up information on anything by searching the web for a latest update.

## Setup Instructions

### Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment (if not already created):

```bash
python -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the backend directory:

```
GEMINI_API_KEY=your_gemini_api_key_here
```

Run the FastAPI server:

```bash
python main.py
# Or use uvicorn directly:
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

### Frontend Setup

Navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Run the development server:

```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

### API Endpoints

#### `GET /`

Health check endpoint

#### `POST /chat`

Chat endpoint for sending messages to the chatbot

**Request Body:**

```json
{
  "message": "Schedule an appointment for tomorrow at 2 PM",
  "thread_id": "optional-thread-id"
}
```

**Response:**

```json
{
  "response": "AI response here",
  "thread_id": "thread-id"
}
```

## Features

- Medical appointment scheduling
- Availability checking
- Appointment listing and cancellation
- Web search capabilities
- Gmail integration for sending confirmation emails
- In-memory conversation state management

## Demonstration

### NOTE: The app demo video is not embedded here due to file size issue from github and so is inside of the static directory for raw download. However, the mail confirmations from the video demo are shown below.

<img src="static/Mail1.png" alt="Mail demo" width="500" height="300">
<img src="static/Mail2.png" alt="Mail demo" width="500" height="300">

## Notes

- The backend uses in-memory storage for appointments and conversation state.
- Data will be lost on server restart
- Each conversation thread maintains its own state using `thread_id`

There are certainly room for improvements in a sense that a persistent storage be added such as database to store all the infromation of the users. Also, only some of the agent features like web search and custom tools have been added to the AI so far. The application could be further written by adding more agents and creating a master orchestration workflow.
