# AI Assistant for Visually Impaired People

A local-only pipeline that extracts text from product label images using **Tesseract OCR**, cleans it, and summarises it via a **local Ollama LLM**.

## Prerequisites

1.  **Tesseract OCR**:
    - Download and install from [UB-Mannheim/tesseract/wiki](https://github.com/UB-Mannheim/tesseract/wiki).
    - Ensure it is installed at `C:\Program Files\Tesseract-OCR\tesseract.exe` OR update `config.py` with the correct path.

2.  **Ollama**:
    - Download and install from [ollama.com](https://ollama.com).
    - Pull the `llama3` model (or update `config.py` with your preferred model):
      ```bash
      ollama pull llama3
      ```

3.  **Python Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

### 1. Start Backend
Open a terminal in the root directory:
```bash
cd backend
python -m uvicorn server:app --reload
```
The server will run at `http://localhost:8000`.

### 2. Start Frontend
Open a new terminal in the root:
```bash
cd frontend
npm run dev
```
Open your browser at `http://localhost:5173`.

### 3. Using the App
1.  **Grant Permissions**: Allow camera and microphone access.
2.  **Voice Commands**:
    - "Open Camera" -> Opens camera view.
    - "Retake Image" / "Take Again" -> Re-opens camera.
    - "Replay" -> Repeats the summary.
    - "Stop" -> Stops speech.
3.  **Capture**: Tap anywhere on the screen or use voice commands.
4.  **Result**: The app will process the image and speak the summary.

## Architecture

- **Frontend**: React + TypeScript (Vite).
- **Backend**: FastAPI (Python).
- **OCR**: Tesseract (Local).
- **AI**: Ollama (Local LLM).

## Troubleshooting

- **Microphone/Camera**: Ensure browser permissions are granted. HTTPS may be required for mobile devices (localhost works for development).
- **Ollama Error**: Ensure `ollama serve` is running and `llama3` is pulled.

