"""
Speech Processing Module
Handles audio recording, transcription, and text-to-speech
"""

import os
import numpy as np
import pyttsx3
import whisper
from typing import Tuple


class SpeechProcessor:
    def __init__(self):
        """Initialize speech processor with whisper and text-to-speech engine"""
        self.whisper_model = None
        self.tts_engine = pyttsx3.init()
        self.tts_engine.setProperty('rate', 150)  # Speed of speech
        self.tts_engine.setProperty('volume', 0.9)  # Volume (0-1)
        
    def initialize_whisper(self, model_name='base'):
        """
        Initialize Whisper model for speech-to-text
        Args:
            model_name: Size of whisper model ('tiny', 'base', 'small', 'medium', 'large')
        """
        try:
            print(f"Loading Whisper model '{model_name}'...")
            print("(This may take a moment on first run)")
            self.whisper_model = whisper.load_model(model_name)
            print(f"[OK] Whisper model '{model_name}' loaded successfully")
        except ImportError:
            print("Error: Whisper not installed. Installing now...")
            try:
                import subprocess
                import sys
                subprocess.check_call([sys.executable, "-m", "pip", "install", "openai-whisper", "--quiet"])
                self.whisper_model = whisper.load_model(model_name)
                print(f"[OK] Whisper installed and model loaded")
            except Exception as e2:
                print(f"Failed to install Whisper: {e2}")
        except Exception as e:
            print(f"Error loading Whisper model: {e}")
            print("Make sure to run: python install_ml_models.py")
    
    def transcribe_audio(self, audio_path: str) -> Tuple[str, dict]:
        """
        Transcribe audio file to text using Whisper
        Args:
            audio_path: Path to audio file
        Returns:
            text: Transcribed text
            result: Full transcription result dictionary
        """
        if self.whisper_model is None:
            return "Model not loaded", {}
        
        try:
            result = self.whisper_model.transcribe(audio_path)
            text = result.get('text', '')
            return text, result
        except Exception as e:
            print(f"Error transcribing audio: {e}")
            return f"Error: {e}", {}
    
    def text_to_speech(self, text: str, output_path: str = None):
        """
        Convert text to speech
        Args:
            text: Text to convert to speech
            output_path: Optional path to save audio file. If None, plays immediately
        """
        try:
            if output_path:
                self.tts_engine.save_to_file(text, output_path)
            else:
                self.tts_engine.say(text)
            
            self.tts_engine.runAndWait()
            print(f"Text-to-speech completed")
        except Exception as e:
            print(f"Error in text-to-speech: {e}")
    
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
