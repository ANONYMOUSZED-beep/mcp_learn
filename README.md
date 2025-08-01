# MCP Learning Project

An AI-powered recipe assistant application with both backend and frontend components.

## Project Structure

```
├── backend/
│   └── server.py          # FastAPI backend server with LLaMA integration
├── frontend/
│   ├── app.py            # Gradio interface for the AI assistant
│   └── appd.html         # HTML interface for recipe queries
├── requirements.txt       # Python dependencies
└── README.md             # Project documentation
```

## Features

- **AI Recipe Assistant**: Generate recipes using ingredients with AI
- **Multiple Interfaces**: 
  - Gradio web interface (`frontend/app.py`)
  - HTML interface (`frontend/appd.html`)
- **Backend API**: FastAPI server with LLaMA model integration
- **Streaming Support**: Real-time response streaming

## Setup Instructions

### Prerequisites

- Python 3.8+
- Git

### Installation

1. Clone the repository:
```bash
git clone https://github.com/ANONYMOUSZED-beep/mcp_learn.git
cd mcp_learn
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up the model:
   - Download a compatible GGUF model file
   - Place it in `backend/models/model.gguf`

### Running the Application

#### Backend Server
```bash
cd backend
uvicorn server:app --reload --port 8000
```

#### Frontend (Gradio)
```bash
cd frontend
python app.py
```

#### Frontend (HTML)
Serve the `appd.html` file using any web server or open directly in browser.

## API Endpoints

### Backend (FastAPI)
- `POST /generate`: Generate AI responses
  ```json
  {
    "prompt": "Your recipe request here"
  }
  ```

### Frontend API
- `POST /ask-ai`: Ask AI for recipe help (used by HTML interface)

## Dependencies

- `fastapi`: Web framework for building APIs
- `uvicorn`: ASGI server
- `llama-cpp-python`: Python bindings for LLaMA
- `gradio`: Machine learning web interface
- `requests`: HTTP library

## Usage

1. Start the backend server
2. Launch either the Gradio interface or serve the HTML file
3. Enter ingredient requests or recipe questions
4. Get AI-generated recipe suggestions

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).
