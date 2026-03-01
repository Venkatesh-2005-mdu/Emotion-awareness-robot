"""
OpenAI Integration Module
Uses OpenAI API to generate contextual responses based on emotion and transcribed text
"""

import os
from typing import Dict, Tuple
from openai import OpenAI


class EmotionAwareAI:
    def __init__(self, api_key: str = None):
        """
        Initialize OpenAI client
        Args:
            api_key: OpenAI API key (if None, uses OPENAI_API_KEY env variable)
        """
        self.api_key = api_key or os.getenv('OPENAI_API_KEY', '')
        
        if self.api_key and not self.api_key.startswith('sk-'):
            print("[WARNING] OPENAI_API_KEY doesn't look like a valid API key (should start with 'sk-')")
        
        if self.api_key:
            self.client = OpenAI(api_key=self.api_key)
        else:
            self.client = None
        
        self.model = os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo')
        self.max_tokens = 150
    
    def generate_response(self, user_text: str, emotion: str, 
                         emotion_probabilities: Dict = None) -> Tuple[str, str]:
        """
        Generate AI response based on user text and detected emotion
        Args:
            user_text: Transcribed text from user
            emotion: Detected emotion label
            emotion_probabilities: Dictionary of emotion probabilities
        Returns:
            response: AI generated response
            status: Success or error status
        """
        try:
            if not self.client or not self.api_key:
                return "APIkey not configured. Please add OPENAI_API_KEY to .env file", "error"
            
            # Create context-aware prompt
            prompt = self._create_prompt(user_text, emotion, emotion_probabilities)
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an empathetic emotion-aware AI assistant. Respond thoughtfully based on the user's emotional state and what they said. Keep responses brief (1-2 sentences) and supportive."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7,
                max_tokens=self.max_tokens
            )
            
            ai_response = response.choices[0].message.content.strip()
            return ai_response, "success"
        
        except Exception as e:
            error_msg = str(e)
            if "authentication" in error_msg.lower() or "api_key" in error_msg.lower():
                return "Authentication failed. Invalid API key in .env file.", "error"
            elif "rate_limit" in error_msg.lower():
                return "Rate limit exceeded. Please try again later.", "error"
            else:
                return f"Error generating response: {error_msg}", "error"
    
    def _create_prompt(self, user_text: str, emotion: str, 
                      emotion_probabilities: Dict = None) -> str:
        """
        Create a context-aware prompt for the AI
        Args:
            user_text: User's transcribed text
            emotion: Detected emotion
            emotion_probabilities: Emotion confidence scores
        Returns:
            prompt: Formatted prompt for OpenAI
        """
        # Emotion-specific instructions
        emotion_instructions = {
            'Sad': 'The user appears sad. Provide an encouraging, uplifting response that acknowledges their feelings and offers positive perspective.',
            'Angry': 'The user appears angry. Provide a calm, soothing response that validates their frustration and suggests constructive perspective.',
            'Fear': 'The user appears fearful. Provide a reassuring, supportive response that acknowledges their concern and offers comfort.',
            'Disgust': 'The user appears disgusted. Provide an understanding response that acknowledges their feelings without being judgmental.',
            'Happy': 'The user appears happy. Provide an enthusiastic, positive response that matches their energy and reinforces their mood.',
            'Surprise': 'The user appears surprised. Provide a balanced response that acknowledges the situation.',
            'Neutral': 'The user appears neutral. Provide a helpful, informative response.'
        }
        
        emotion_guide = emotion_instructions.get(emotion, 'Respond empathetically based on the user\'s emotional state.')
        
        emotion_context = f"The user is feeling {emotion}."
        
        if emotion_probabilities:
            top_emotions = sorted(emotion_probabilities.items(), 
                                 key=lambda x: x[1], reverse=True)[:3]
            confidence_str = " | ".join([f"{e[0]} ({e[1]*100:.1f}%)" 
                                      for e in top_emotions])
            emotion_context += f"\nDetected emotions: {confidence_str}"
        
        prompt = f"""{emotion_context}

User said: "{user_text}"

{emotion_guide} Keep your response brief (1-2 sentences), supportive, and appropriate for their emotional state."""
        
        return prompt
    
    def set_model(self, model: str):
        """Set the OpenAI model to use"""
        self.model = model
    
    def set_max_tokens(self, tokens: int):
        """Set maximum tokens for response"""
        self.max_tokens = tokens
