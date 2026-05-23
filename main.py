import sys
import os
import json
import argparse
from crew_pipeline import SciFiProductionCrew

def print_separator(title=None):
    if title:
        width = 80
        padding = (width - len(title) - 4) // 2
        print("\n" + "=" * padding + f"  {title}  " + "=" * padding)
    else:
        print("\n" + "=" * 80)

def main():
    parser = argparse.ArgumentParser(description="Multi-Agent Sci-Fi Production Pipeline Runner")
    parser.add_argument(
        "--prompt", 
        type=str, 
        default="A mechanic trapped in a room with a malfunctioning, inverted gravity drive",
        help="Core idea/prompt for the writer agent"
    )
    args = parser.parse_args()

    # Verify that GEMINI_API_KEY environment variable is set
    if "GEMINI_API_KEY" not in os.environ:
        print("\n[!] ERROR: GEMINI_API_KEY environment variable is not set.", file=sys.stderr)
        print("Please set the environment variable first. Example:", file=sys.stderr)
        print("  On Windows (CMD):  set GEMINI_API_KEY=your_api_key_here", file=sys.stderr)
        print("  On Windows (PS):   $env:GEMINI_API_KEY=\"your_api_key_here\"", file=sys.stderr)
        print("  On Linux/Mac:      export GEMINI_API_KEY=\"your_api_key_here\"\n", file=sys.stderr)
        sys.exit(1)

    print_separator("Sci-Fi Production Pipeline Startup")
    print(f"Core Idea: '{args.prompt}'")
    print("Orchestrating agents...")

    try:
        # Initialize the production crew
        crew = SciFiProductionCrew()

        # Step 1: Run Writer Agent
        print_separator("AGENT 1: Prolific Sci-Fi Screenwriter")
        raw_script = crew.run_writer_agent(args.prompt)
        print("\n--- Raw Script Outline ---")
        print(raw_script)

        # Step 2: Run Physics Consultant
        print_separator("AGENT 2: Hard Sci-Fi Theoretical Physicist")
        refined_script = crew.run_physics_consultant(raw_script)
        print("\n--- Mathematically & Physically Plausible Script ---")
        print(refined_script)

        # Step 3: Run Visualizer Agent (Storyboard Creator)
        print_separator("AGENT 3: Cinematic Director & Prompt Engineer")
        storyboard = crew.run_visualizer_agent(refined_script)
        
        # Output the final storyboard as JSON
        print_separator("Structured Production Storyboard (JSON)")
        storyboard_json = json.dumps(storyboard, indent=2)
        print(storyboard_json)
        
        print_separator("Pipeline Completed Successfully")
        
    except ValueError as ve:
        print(f"\n[!] Configuration or Validation Error: {ve}", file=sys.stderr)
        sys.exit(1)
    except RuntimeError as re:
        print(f"\n[!] Pipeline Execution Error: {re}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"\n[!] Unexpected Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
