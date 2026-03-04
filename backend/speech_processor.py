"""
Speech Processing Module
Handles audio recording, transcription (via OpenAI API), and text-to-speech
"""

import os
import numpy as np
import pyttsx3
from typing import Tuple
from openai import OpenAI


class SpeechProcessor:
    def __init__(self, api_key=None):
        """Initialize speech processor with OpenAI Whisper API and text-to-speech engine"""
        self.whisper_model = None  # Not used anymore - using OpenAI API
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        self.client = OpenAI(api_key=self.api_key) if self.api_key else None
        
        # Initialize pyttsx3 with error handling (some systems like Pi may not have espeak)
        self.tts_engine = None
        try:
            self.tts_engine = pyttsx3.init()
            self.tts_engine.setProperty('rate', 150)  # Speed of speech
            self.tts_engine.setProperty('volume', 0.9)  # Volume (0-1)
            print("[OK] Text-to-speech engine (pyttsx3) initialized")
        except Exception as e:
            print(f"[WARNING] pyttsx3 initialization failed: {str(e)}")
            print("[WARNING] TTS will be limited. Install espeak: sudo apt-get install espeak")
            self.tts_engine = None
        
    def initialize_whisper(self, model_name='base'):
        """
        Deprecated - using OpenAI Whisper API instead of local model.
        This method is kept for backward compatibility but does nothing.
        """
        print("[INFO] Using OpenAI Whisper API (cloud-based). Local Whisper not needed.")
        print("[INFO] Ensure OPENAI_API_KEY is set in .env file.")
        pass
    
    def transcribe_audio(self, audio_path: str) -> Tuple[str, dict]:
        """
        Transcribe audio file to text using OpenAI Whisper API (cloud-based)
        Args:
            audio_path: Path to audio file
        Returns:
            text: Transcribed text
            result: Transcription result dictionary with language info
        """
        if self.client is None:
            error = "OpenAI API key not configured. Set OPENAI_API_KEY in .env"
            print(f"Error: {error}")
            return f"Error: {error}", {}
        
        try:
            with open(audio_path, 'rb') as audio_file:
                transcript = self.client.audio.transcriptions.create(
                    model="whisper-1",
                    file=audio_file,
                    language="en"  # Optional: specify language for faster processing
                )
            
            text = transcript.text
            result = {
                'text': text,
                'language': 'en',
                'language_probability': 1.0
            }
            print(f"[OK] Transcription via OpenAI Whisper API: {text[:100]}...")
            return text, result
        except Exception as e:
            error_msg = f"OpenAI Whisper API error: {str(e)}"
            print(error_msg)
            return f"Error: {error_msg}", {}
    
    def text_to_speech(self, text: str, output_path: str = None):
        """
        Convert text to speech
        Args:
            text: Text to convert to speech
            output_path: Optional path to save audio file. If None, plays immediately
        """
        if self.tts_engine is None:
            print("[WARNING] TTS engine not available. Install espeak: sudo apt-get install espeak")
            return
        
        try:
            if output_path:
                self.tts_engine.save_to_file(text, output_path)
            else:
                self.tts_engine.say(text)
            
            self.tts_engine.runAndWait()
            print(f"[OK] Text-to-speech completed")
        except Exception as e:
            print(f"[WARNING] Text-to-speech error: {e}")
    
    def set_tts_properties(self, rate: int = 150, volume: float = 0.9, voice: int = 0):
        """
        Set text-to-speech properties
        Args:
            rate: Speech rate (words per minute)
            volume: Volume level (0-1)
            voice: Voice ID to use
        """
        try:
            self.tts_engine.setProperty('rate', rate)
            self.tts_engine.setProperty('volume', volume)
            
            voices = self.tts_engine.getProperty('voices')
            if voice < len(voices):
                self.tts_engine.setProperty('voice', voices[voice].id)
        except Exception as e:
            print(f"Error setting TTS properties: {e}")
    
    def get_available_voices(self) -> list:
        """Get list of available voices"""
        try:
            voices = self.tts_engine.getProperty('voices')
            voice_list = []
            for i, voice in enumerate(voices):
                voice_list.append({
                    'id': i,
                    'name': voice.name,
                    'languages': voice.languages
                })
            return voice_list
        except Exception as e:
            print(f"Error getting voices: {e}")
            return []
