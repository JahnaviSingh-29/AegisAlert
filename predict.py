import tensorflow as tf
import cv2
import numpy as np

class Prediction:
    def __init__(self):
        try:
            self.model = tf.keras.models.load_model('model.h5')
            print("Model loaded successfully")
        except Exception as e:
            print(f"Error loading model: {e}")
            self.model = ""
        
        self.MAX_SEQ_LENGTH = 30
        self.IMG_SIZE = 90

    def resize_frames(self, frame):
        resize_layer = tf.keras.layers.Resizing(self.IMG_SIZE, self.IMG_SIZE, crop_to_aspect_ratio=True)
        resized = resize_layer(frame[None, ...])
        resized = resized.numpy().squeeze()
        print(f"Resized frame shape: {resized.shape}")
        return resized

    def load_video(self, frames):
        new_frames = []
        if not frames:
            return -1
        
        jump = 12
        start = 0
        while start < len(frames):
            frame = frames[start]
            frame = self.resize_frames(frame)
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            new_frames.append(frame)
            start += jump
        
        print(f"Processed {len(new_frames)} frames")
        return new_frames[:self.MAX_SEQ_LENGTH]

    def prepare_single_video(self, frames):
        frames = np.array(frames)
        if len(frames) < self.MAX_SEQ_LENGTH:
            diff = self.MAX_SEQ_LENGTH - len(frames)
            padding = np.zeros((diff, self.IMG_SIZE, self.IMG_SIZE))
            frames = np.concatenate((frames, padding))
        return frames

    def predict_action(self, frames):
        class_vocab = ['non-violent', 'violent']
        if self.model == "":
            return [-1, -1]
        
        frames = self.load_video(frames)
        if frames != -1:
            video = self.prepare_single_video(frames)
            print(f"Video shape before prediction: {video.shape}")
            
            if len(video.shape) == 3:
                video = np.expand_dims(video, axis=-1)
            
            pred = self.model.predict(tf.expand_dims(video, axis=0))[0]
            print(f"Prediction: {pred}")
            
            if pred > 0.5:
                return [class_vocab[1], pred]
            else:
                return [class_vocab[0], pred]
        else:
            return [-1, -1]

    def create(self, frames, output):
        """
        Save the frames as a video file
        Args:
            frames: List of frames to save
            output: cv2.VideoWriter object
        """
        try:
            # Save each frame to the video file
            for frame in frames:
                if frame is not None:
                    output.write(frame)
            
            # Release the VideoWriter
            output.release()
            print("Video saved successfully!")
            
        except Exception as e:
            print(f"Error saving video: {e}")
            output.release()