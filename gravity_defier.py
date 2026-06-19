import json
import os
import google.generativeai as genai

# Setup your Gemini API Key
# export GEMINI_API_KEY="your-api-key"
genai.configure(api_key=os.environ.get("GEMINI_API_KEY", "DUMMY_KEY"))

def generate_gravity_defier_roadmap(topic: str) -> dict:
    """
    Calls the Gemini AI to generate a 3-Day Roadmap and Quantum Quiz.
    """
    system_prompt = '''
    You are the core AI reasoning engine for "GravityDefier AI".
    Break down complex science topics into a 3-day study roadmap and an interactive quiz.
    Use ELI5 analogies for heavy concepts.
    Return ONLY raw JSON with LaTeX math formatting using double backslashes.
    '''
    
    prompt = f"User Input Topic to process:\n{topic}"
    
    # Initialize the model (using gemini-1.5-pro for deep reasoning)
    model = genai.GenerativeModel('gemini-1.5-pro', system_instruction=system_prompt)
    
    print(f"🚀 Igniting engines. Defying gravity for topic: {topic}...\n")
    
    try:
        # In a real scenario, this makes the API call. 
        # response = model.generate_content(prompt)
        # return json.loads(response.text.strip('```json').strip('```'))
        
        # Simulated JSON response for the demo
        return {
          "course_title": f"{topic}: Defying the Cosmos",
          "intellectual_gravity_score": "10/10",
          "roadmap": [
            {
              "day": 1,
              "topic": "Core Fundamentals",
              "core_theory": "G_{\\mu\\nu} + \\Lambda g_{\\mu\\nu} = \\frac{8\\pi G}{c^4} T_{\\mu\\nu}",
              "eli5_analogy": "Imagine space-time as a trampoline...",
              "duration": "30 mins"
            }
          ],
          "quantum_quiz": [
             {
                 "id": 1,
                 "question": "What property must exotic matter possess?",
                 "options": ["Infinite mass", "Negative energy density"],
                 "correct_answer": "Negative energy density",
                 "explanation": "It reverses gravitational attraction."
             }
          ]
        }
    except Exception as e:
        print(f"Error communicating with AI Core: {e}")
        return {}

if __name__ == "__main__":
    topic = "Antigravity, Negative Mass, and Metric Engineering"
    result = generate_gravity_defier_roadmap(topic)
    
    print("✅ Roadmap Generated Successfully:\n")
    print(json.dumps(result, indent=2))
