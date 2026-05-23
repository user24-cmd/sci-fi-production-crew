import os
import sys
from flask import Flask, render_template, request, jsonify
from crew_pipeline import SciFiProductionCrew

app = Flask(__name__, template_folder='templates')

@app.route('/')
def index():
    """
    Serve the main high-fidelity Sci-Fi Production Dashboard.
    """
    return render_template('index.html')

@app.route('/api/generate', methods=['POST'])
def generate():
    """
    API endpoint that orchestrates the three AI agents:
    1. Writer Agent (raw outline)
    2. Physics Consultant Agent (hard sci-fi validation/rewrite)
    3. Storyboard Visualizer Agent (Midjourney prompts creation)
    """
    # Verify GEMINI_API_KEY environment variable is configured
    if "GEMINI_API_KEY" not in os.environ or not os.environ["GEMINI_API_KEY"].strip():
        return jsonify({
            "error": "GEMINI_API_KEY environment variable is not configured. "
                     "Please set this environment variable (e.g., $env:GEMINI_API_KEY='your_key' in PowerShell) "
                     "before running the pipeline."
        }), 400

    data = request.get_json() or {}
    core_idea = data.get('core_idea', '').strip()

    if not core_idea:
        return jsonify({"error": "Story core idea prompt is required."}), 400

    print("==================================================")
    print(f"WEB PIPELINE RECEIVED: '{core_idea}'")
    print("==================================================")

    try:
        # Initialize the production crew pipeline
        crew = SciFiProductionCrew()

        # Step 1: Screenwriter Agent
        print(" > Running Agent 1: Sci-Fi Writer...")
        raw_script = crew.run_writer_agent(core_idea)

        # Step 2: Physics Consultant Agent
        print(" > Running Agent 2: Theoretical Physicist...")
        refined_script = crew.run_physics_consultant(raw_script)

        # Step 3: Visualizer Agent
        print(" > Running Agent 3: Cinematic Director...")
        storyboard = crew.run_visualizer_agent(refined_script)

        print("Web pipeline completed successfully!")
        return jsonify({
            "raw_script": raw_script,
            "refined_script": refined_script,
            "storyboard": storyboard
        })

    except ValueError as ve:
        print(f"[!] Validation Error in pipeline: {ve}", file=sys.stderr)
        return jsonify({"error": f"Validation Error: {ve}"}), 400
    except RuntimeError as re:
        print(f"[!] Runtime API Error in pipeline: {re}", file=sys.stderr)
        return jsonify({"error": f"API Error: {re}"}), 500
    except Exception as e:
        print(f"[!] Unexpected error in pipeline: {e}", file=sys.stderr)
        return jsonify({"error": f"An unexpected pipeline error occurred: {e}"}), 500

if __name__ == '__main__':
    print("==================================================")
    print("Sci-Fi Production Crew Web UI starting...")
    print("Dashboard address: http://127.0.0.1:5000")
    print("==================================================")
    # Run locally inside venv
    app.run(host='127.0.0.1', port=5000, debug=True)
