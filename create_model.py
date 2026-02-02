import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv3D, LSTM, Dense, Dropout, Bidirectional, MaxPool3D, Flatten
import numpy as np

def create_model():
    # Initialize the model
    model = Sequential()
    
    # First Conv3D layer
    model.add(Conv3D(filters=16, kernel_size=(3, 3, 3), input_shape=(30, 90, 90, 1), padding='same'))
    model.add(MaxPool3D(pool_size=(1, 2, 2), padding='same'))
    
    # Second Conv3D layer
    model.add(Conv3D(filters=32, kernel_size=(3, 3, 3), padding='same'))
    model.add(MaxPool3D(pool_size=(1, 2, 2), padding='same'))
    
    # Third Conv3D layer
    model.add(Conv3D(filters=64, kernel_size=(3, 3, 3), padding='same'))
    model.add(MaxPool3D(pool_size=(1, 2, 2), padding='same'))
    
    # Flatten the output and feed it into dense layers
    model.add(Flatten())
    model.add(Dense(128, activation='relu'))
    model.add(Dropout(0.2))
    model.add(Dense(64, activation='relu'))
    model.add(Dense(1, activation='sigmoid'))
    
    # Compile the model
    model.compile(optimizer='adam',
                 loss='binary_crossentropy',
                 metrics=['accuracy'])
    
    return model

# Create some dummy data for training
def create_dummy_data():
    # Create 100 dummy video sequences
    X = np.random.random((100, 30, 90, 90, 1))  # 100 videos, 30 frames each, 90x90 pixels, 1 channel
    # Create dummy labels (0 for non-violent, 1 for violent)
    y = np.random.randint(0, 2, 100)
    return X, y

if __name__ == "__main__":
    print("Creating and training the model...")
    
    # Create the model
    model = create_model()
    
    # Create dummy data
    X, y = create_dummy_data()
    
    # Train the model
    model.fit(X, y, epochs=5, batch_size=8, validation_split=0.2)
    
    # Save the model
    model.save('model.h5')
    print("Model saved as 'model.h5'")