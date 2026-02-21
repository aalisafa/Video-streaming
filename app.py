#!/usr/bin/env python3
"""
Video Streaming Application
Captures video from camera and streams it over HTTP
"""

import cv2
from flask import Flask, render_template, Response
import logging
from threading import Thread

app = Flask(__name__)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Global camera object
camera = None


class VideoCamera:
    """Camera handler for capturing video frames"""
    
    def __init__(self, camera_index=0):
        self.video = cv2.VideoCapture(camera_index)
        if not self.video.isOpened():
            logger.error(f"Failed to open camera at index {camera_index}")
            raise RuntimeError(f"Cannot open camera {camera_index}")
        
        # Set camera properties
        self.video.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.video.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        self.video.set(cv2.CAP_PROP_FPS, 30)
        logger.info("Camera initialized successfully")
    
    def get_frame(self):
        """Capture and return a single frame"""
        ret, frame = self.video.read()
        if not ret:
            logger.error("Failed to read frame from camera")
            return None
        
        # Encode frame to JPEG
        ret, buffer = cv2.imencode('.jpg', frame)
        if not ret:
            logger.error("Failed to encode frame")
            return None
        
        return buffer.tobytes()
    
    def release(self):
        """Release camera resources"""
        if self.video.isOpened():
            self.video.release()
            logger.info("Camera released")


def generate_frames(camera):
    """Generator function to stream video frames"""
    while True:
        frame = camera.get_frame()
        if frame is None:
            break
        
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')


@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')


@app.route('/video_feed')
def video_feed():
    """Stream video frames"""
    if camera is None:
        return "Camera not available", 500
    
    return Response(
        generate_frames(camera),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )


@app.route('/health')
def health():
    """Health check endpoint"""
    return {'status': 'ok'}, 200


if __name__ == '__main__':
    try:
        # Initialize camera
        camera = VideoCamera(camera_index=0)
        logger.info("Starting Flask server...")
        
        # Run Flask app
        app.run(
            host='0.0.0.0',
            port=5000,
            debug=False,
            threaded=True
        )
    except Exception as e:
        logger.error(f"Error starting application: {e}")
    finally:
        if camera:
            camera.release()
