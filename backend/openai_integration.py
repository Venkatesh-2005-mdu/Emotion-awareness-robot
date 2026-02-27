"""
OpenAI Integration Module
Uses OpenAI API to generate contextual responses based on emotion and transcribed text
"""

import os
from typing import Dict, Tuple
import openai


class EmotionAwareAI:
    def __init__(self, api_key: str = None):
        """
        Initialize OpenAI client
        Args:
            api_key: OpenAI API key (if None, uses OPENAI_API_KEY env variable)
        """
        if api_key:
            openai.api_key = api_key
        else:
            openai.api_key = os.getenv('OPENAI_API_KEY', '')
        
        self.model = "gpt-3.5-turbo"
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
            if not openai.api_key:
                return "APIkey not configured", "error"
            
            # Create context-aware prompt
            prompt = self._create_prompt(user_text, emotion, emotion_probabilities)
            
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an empathetic emotion-aware AI assistant. Respond thoughtfully based on the user's emotional state and what they said."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7,
                max_tokens=self.max_tokens
            )
            
            ai_response = response['choices'][0]['message']['content'].strip()
            return ai_response, "success"
        
        except openai.error.AuthenticationError:
            return "Authentication failed. Invalid API key.", "error"
        except openai.error.RateLimitError:
            return "Rate limit exceeded. Please try again later.", "error"
        except Exception as e:
            return f"Error generating response: {str(e)}", "error"
    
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
        emotion_context = f"The user is feeling {emotion}."
        
        if emotion_probabilities:
            top_emotions = sorted(emotion_probabilities.items(), 
                                 key=lambda x: x[1], reverse=True)[:3]
            confidence_str = " ".join([f"{e[0]} ({e[1]:.2%})" 
                                      for e in top_emotions])
            emotion_context += f"\nDetected emotions: {confidence_str}"
        
        prompt = f"""{emotion_context}

User said: "{user_text}"

Please respond empathetically to what the user said, considering their emotional state. Keep your response brief and supportive."""
        
        return prompt
    
    def set_model(self, model: str):
        """Set the OpenAI model to use"""
        self.model = model
    
    def set_max_tokens(self, tokens: int):
        """Set maximum tokens for response"""
        self.max_tokens = tokens
