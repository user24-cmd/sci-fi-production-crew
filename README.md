# 🌌 Multi-Agent Sci-Fi Production Crew

An advanced, high-fidelity multi-agent pipeline designed to brainstorm, scientifically validate, and visually storyboard hard science fiction screenplays. Powered by native **Google GenAI** and **Gemini 2.5 Flash**, this dashboard and command-line application orchestrate three collaborative AI agents to take your raw ideas and transform them into production-ready concepts.

---

## 🚀 Key Features

*   **Multi-Agent Pipeline**:
    1.  **Prolific Sci-Fi Screenwriter**: Brainstorms and drafts a compelling, atmospheric 3-scene outline.
    2.  **Theoretical Physicist (Physics Consultant)**: Reviews and rewrites technical dialogue, ensuring concepts like warp metrics, quantum mechanics, and gravitation sound mathematically and physically plausible.
    3.  **Cinematic Director & Prompt Engineer**: Parses the script and designs high-quality, production-grade storyboard visual prompts (optimized for Midjourney or Runway).
*   **Modern Web Dashboard**: Sleek, immersive sci-fi themed glassmorphic UI built with Flask to trigger pipelines, view real-time logs, and inspect generated scripts and image prompts.
*   **Robust CLI Application**: A script runner (`main.py`) to execute prompt pipelines from the command line and output structured JSON storyboards.
*   **Resilient API Handling**: Implements full exponential backoff and jitter retry mechanisms to confidently handle network or API rate limits.

---

## 🛠️ Tech Stack

*   **Core Logic**: Python 3.10+
*   **Web Framework**: Flask
*   **AI Engine**: Google GenAI SDK (`google-genai`), using the state-of-the-art `gemini-2.5-flash` model
*   **Design System**: Immersive glassmorphic vanilla CSS/HTML dashboard

---

## ⚙️ Setup & Installation

### 1. Clone & Navigate
```bash
git clone <your-repository-url>
cd <repository-folder>
```

### 2. Configure Virtual Environment & Install Dependencies
Create and activate a Python virtual environment:
```bash
# On Windows (PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# On Windows (CMD)
python -m venv .venv
.\.venv\Scripts\activate.bat

# On Linux/macOS
python3 -m venv .venv
source .venv/bin/activate
```

Install requirements:
```bash
pip install -r requirements.txt
```
*(Note: If `requirements.txt` is not present, you can install packages manually: `pip install flask google-genai pydantic`)*

### 3. Set API Key Environment Variable
Get a Gemini API Key from [Google AI Studio](https://aistudio.google.com/) and configure it in your terminal environment:

*   **Windows (PowerShell)**:
    ```powershell
    $env:GEMINI_API_KEY="your_api_key_here"
    ```
*   **Windows (Command Prompt)**:
    ```cmd
    set GEMINI_API_KEY=your_api_key_here
    ```
*   **Linux/macOS**:
    ```bash
    export GEMINI_API_KEY="your_api_key_here"
    ```

---

## 🖥️ How to Run

### Option A: The Web Dashboard (Recommended)
Launch the Flask development server:
```bash
python app.py
```
Open your browser and navigate to **[http://127.0.0.1:5000](http://127.0.0.1:5000)**. Enter a core narrative concept (e.g., *"A technician repairing a solar harvester on a mercury tide-locked base when a solar flare erupts"*) and watch the agents collaborate in real-time.

### Option B: The CLI Application
Run the command-line pipeline directly:
```bash
python main.py --prompt "A mechanic trapped in a room with a malfunctioning, inverted gravity drive"
```
The CLI will print each agent's execution phase clearly and output the final structured storyboard as formatted JSON.

---

## 📁 Repository Structure

```
├── app.py                  # Flask Web Server and API endpoints
├── crew_pipeline.py        # Core Multi-Agent Crew & Google GenAI Client wrapper
├── main.py                 # Command line runner for the script pipeline
├── setup.py                # Package setup script
├── templates/
│   └── index.html          # Sci-Fi glassmorphism Web Dashboard
├── .gitignore              # Standard git exclusion configurations
└── README.md               # Project documentation (this file)
```

---

## 🪐 License

This project is open-source and available under the MIT License. Feel free to fork, expand the crew with more specialized agents, and shoot for the stars!
