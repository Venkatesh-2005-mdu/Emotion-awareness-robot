"""
Create emotion detection model if it doesn't exist
Simple CNN model for emotion classification - uses .keras format for better compatibility
"""

import os
import tensorflow as tf

def create_emotion_model(force_create=False):
    """Create a simple emotion detection model"""
    
    print("Creating emotion detection model...")
    
    # Create models directory if it doesn't exist
    os.makedirs('models', exist_ok=True)
    
    # Use .keras format instead of H5 for better compatibility
    model_path = 'models/emotion_model.keras'
    h5_fallback = 'models/emotion_model.h5'
    
    # If model already exists and not forcing creation, skip
    if os.path.exists(model_path) and not force_create:
        print(f"Model already exists at {model_path}")
        return model_path
    
    # Delete old H5 model if it exists (old format)
    if os.path.exists(h5_fallback):
        try:
            os.remove(h5_fallback)
            print(f"Removed old H5 model format")
        except:
            pass
    
    try:
        # Simple CNN model - pure Sequential without Lambda layers
        model = tf.keras.Sequential([
            tf.keras.layers.InputLayer(input_shape=(48, 48, 1)),
            
            # Block 1
            tf.keras.layers.Conv2D(32, (3, 3), activation='relu', padding='same'),
            tf.keras.layers.BatchNormalization(),
            tf.keras.layers.MaxPooling2D((2, 2)),
            tf.keras.layers.Dropout(0.2),
            
            # Block 2
            tf.keras.layers.Conv2D(64, (3, 3), activation='relu', padding='same'),
            tf.keras.layers.BatchNormalization(),
            tf.keras.layers.MaxPooling2D((2, 2)),
            tf.keras.layers.Dropout(0.2),
            
            # Block 3
            tf.keras.layers.Conv2D(128, (3, 3), activation='relu', padding='same'),
            tf.keras.layers.BatchNormalization(),
            tf.keras.layers.MaxPooling2D((2, 2)),
            tf.keras.layers.Dropout(0.2),
            
            # Fully connected
            tf.keras.layers.Flatten(),
            tf.keras.layers.Dense(256, activation='relu'),
            tf.keras.layers.BatchNormalization(),
            tf.keras.layers.Dropout(0.5),
            
            # Output layer - 7 emotions
            tf.keras.layers.Dense(7, activation='softmax')
        ])
        
        # Compile model
        model.compile(
            optimizer='adam',
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )
        
        # Save model in native Keras format (.keras)
        model.save(model_path)
        print(f"✓ Emotion model created and saved to {model_path}")
        print(f"  Model parameters: ~{model.count_params():,}")
        print(f"  Architecture: 32→64→128 Conv filters, 256 Dense, 7 output emotions")
        
        return model_path
        
    except Exception as e:
        print(f"Error creating emotion model: {e}")
        return None

if __name__ == '__main__':
    create_emotion_model()
