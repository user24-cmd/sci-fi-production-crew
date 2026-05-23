import os
import time
import random
from typing import List
from pydantic import BaseModel, Field
from google import genai
from google.genai import types
from google.genai.errors import APIError

class StoryboardScene(BaseModel):
    scene_number: int = Field(..., description="The sequential number of the scene, starting at 1.")
    visual_summary: str = Field(..., description="A concise summary of the visual action happening in the scene.")
    image_prompt: str = Field(..., description="A highly optimized, production-grade prompt for Midjourney or Runway describing the scene with camera angles, lighting, mood, color palette, and cinematic style.")

class SciFiProductionCrew:
    """
    A lightweight Multi-Agent Sci-Fi Production Pipeline that orchestrates 
    three distinct Gemini agents to collaboratively create script outlines, 
    physically consult on sci-fi dialogue, and visualize a production storyboard.
    """
    def __init__(self):
        # 1. Retrieve the Gemini API key from environment variables
        api_key = os.environ.get("GEMINI_API_KEY")
        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY environment variable is not set.\n"
                "Please configure this environment variable (e.g., set GEMINI_API_KEY=your_key) "
                "before running the pipeline."
            )
        
        # 2. Initialize the native Google GenAI client
        try:
            self.client = genai.Client(api_key=api_key)
        except Exception as e:
            raise RuntimeError(f"Failed to initialize the Gemini client: {e}")

    def _generate_content_with_retry(self, *args, **kwargs):
        """
        Helper method to call generate_content with exponential backoff retry logic.
        Handles transient 503 (Unavailable), 500 (Internal), and 429 (Rate Limit) errors.
        """
        max_retries = 5
        initial_delay = 1.5
        backoff_factor = 2.0
        
        for attempt in range(max_retries):
            try:
                return self.client.models.generate_content(*args, **kwargs)
            except APIError as e:
                # Retrieve the error code
                code = getattr(e, 'code', None)
                message = getattr(e, 'message', str(e))
                
                # Check for transient error codes:
                # 503 (Unavailable), 429 (Too Many Requests / Resource Exhausted), 500 (Internal Server Error)
                is_transient = (
                    code in [500, 503, 429] or 
                    any(status in str(e).upper() for status in ["503", "500", "429", "UNAVAILABLE", "INTERNAL", "RESOURCE_EXHAUSTED", "RATE_LIMIT"])
                )
                
                if is_transient and attempt < max_retries - 1:
                    # Calculate exponential backoff with a small random jitter
                    delay = initial_delay * (backoff_factor ** attempt) + random.uniform(0, 1.0)
                    print(f"   [!] Gemini API transient error ({code or 'APIError'}: {message}). Retrying in {delay:.2f} seconds... (Attempt {attempt + 1}/{max_retries})")
                    time.sleep(delay)
                else:
                    raise e
            except Exception as e:
                # Non-API errors are raised immediately
                raise e

    def run_writer_agent(self, core_idea: str) -> str:
        """
        Persona: Prolific Sci-Fi Screenwriter
        Task: Draft a short, compelling 3-scene script outline based on the core_idea.
        """
        if not core_idea or not core_idea.strip():
            raise ValueError("The core_idea cannot be empty or blank.")
            
        system_instruction = (
            "You are a Prolific Sci-Fi Screenwriter. Your task is to draft a short, compelling "
            "3-scene script outline based on the core idea provided. "
            "It must include scene headings, atmospheric descriptions, and realistic script dialogue."
        )
        
        prompt = f"Develop a 3-scene script outline based on this core idea: '{core_idea}'."
        
        print(" > Writer Agent: Brainstorming and drafting script...")
        try:
            response = self._generate_content_with_retry(
                model="gemini-2.5-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction,
                    temperature=0.7,
                )
            )
            
            if not response.text:
                raise ValueError("Writer Agent received an empty response from the API.")
                
            return response.text
            
        except APIError as e:
            raise RuntimeError(f"Gemini API Error in Writer Agent: {e}")
        except Exception as e:
            raise RuntimeError(f"Unexpected error in Writer Agent: {e}")

    def run_physics_consultant(self, raw_script: str) -> str:
        """
        Persona: Hard Sci-Fi Theoretical Physicist
        Task: Review the raw_script and rewrite technical dialogue and descriptions 
              so they sound mathematically and physically plausible within sci-fi logic.
        """
        if not raw_script or not raw_script.strip():
            raise ValueError("The raw_script cannot be empty or blank.")
            
        system_instruction = (
            "You are a Hard Sci-Fi Theoretical Physicist. Your task is to review the raw script. "
            "Rewrite technical dialogue and descriptions so the sci-fi elements (like gravitational manipulation, "
            "field metrics, spacetime metrics, quantum entanglement, and drive systems) sound mathematically "
            "and physically plausible within hard sci-fi logic. Maintain the original 3-scene narrative structure "
            "and character relationships, but significantly upgrade the realism and depth of the scientific terminology."
        )
        
        prompt = f"Please review and refine this raw script:\n\n{raw_script}"
        
        print(" > Physics Consultant: Fact-checking and rewriting technical elements...")
        try:
            response = self._generate_content_with_retry(
                model="gemini-2.5-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction,
                    temperature=0.4,
                )
            )
            
            if not response.text:
                raise ValueError("Physics Consultant received an empty response from the API.")
                
            return response.text
            
        except APIError as e:
            raise RuntimeError(f"Gemini API Error in Physics Consultant: {e}")
        except Exception as e:
            raise RuntimeError(f"Unexpected error in Physics Consultant: {e}")

    def run_visualizer_agent(self, refined_script: str) -> list:
        """
        Persona: Cinematic Director & Prompt Engineer
        Task: Parse the refined script. For each scene, output a structured object containing 
              'scene_number', 'visual_summary', and a highly optimized 'image_prompt'.
        """
        if not refined_script or not refined_script.strip():
            raise ValueError("The refined_script cannot be empty or blank.")
            
        system_instruction = (
            "You are a Cinematic Director & Prompt Engineer. Your task is to parse the refined sci-fi script "
            "and generate a storyboard. For each of the three scenes, output a structured object containing "
            "'scene_number', 'visual_summary', and a highly optimized, production-grade 'image_prompt' "
            "ready for Midjourney or Runway. The image prompt must include details like framing, lighting, "
            "atmosphere, and cinematic camera specifications."
        )
        
        prompt = f"Parse this refined script and produce the structured storyboard:\n\n{refined_script}"
        
        print(" > Visualizer Agent: Generating cinematic image prompts and structuring storyboard...")
        try:
            response = self._generate_content_with_retry(
                model="gemini-2.5-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction,
                    response_mime_type="application/json",
                    response_schema=List[StoryboardScene],
                    temperature=0.3,
                )
            )
            
            # Retrieve the parsed structured output
            scenes_data: List[StoryboardScene] = response.parsed
            
            if not scenes_data:
                raise ValueError("Visualizer Agent received an empty or unparseable response from the API.")
            
            # Format output as a list of dictionaries for clean serialization
            storyboard = []
            for scene in scenes_data:
                try:
                    storyboard.append(scene.model_dump())
                except AttributeError:
                    storyboard.append(scene.dict())
                    
            return storyboard
            
        except APIError as e:
            raise RuntimeError(f"Gemini API Error in Visualizer Agent: {e}")
        except Exception as e:
            raise RuntimeError(f"Unexpected error in Visualizer Agent: {e}")
