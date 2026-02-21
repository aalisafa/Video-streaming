# Video Streaming Application

A real-time video streaming application that captures video from your camera and streams it over HTTP using Flask and OpenCV.

## Features

- 📹 Real-time video capture from camera
- 🌐 Web-based streaming interface
- 🔄 Automatic reconnection support
- 📊 Stream health monitoring
- 🎨 Responsive design
- 🔒 Simple and secure local streaming

## Prerequisites

- Python 3.7 or higher
- A working camera/webcam
- Flask and OpenCV libraries

## Installation

1. Clone or navigate to the project directory:
```bash
cd "Video streaming"
```

2. Create a virtual environment (optional but recommended):
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Start the application:
```bash
python app.py
```

2. Open your web browser and navigate to:
```
http://localhost:5000
```

3. You should see the live video stream from your camera.

## Configuration

### Camera Settings

You can modify camera settings in `app.py`:

```python
# Change camera index (0 for default, 1 for second camera, etc.)
camera = VideoCamera(camera_index=0)

# Modify frame properties in VideoCamera.__init__():
self.video.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)  # Width
self.video.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)  # Height
self.video.set(cv2.CAP_PROP_FPS, 60)  # Frame rate
```

### Server Settings

Modify server settings in the `if __name__ == '__main__':` section:

```python
app.run(
    host='0.0.0.0',  # Change to access from network
    port=5000,       # Change port number
    debug=False      # Set to True for development
)
```

## Accessing Stream from Network

To access the stream from other devices on your network:

1. Find your machine's IP address
2. Replace `localhost` with your IP in the browser:
```
http://<YOUR_IP>:5000
```

## Troubleshooting

### Camera not found
- Check if your camera is properly connected
- Try changing the camera index in `app.py` (0, 1, 2, etc.)

### Permission denied errors
- On Linux/Mac: Grant camera permissions to your user
- On Windows: Check camera permissions in Settings

### Stream not displaying
- Check if the Flask server is running
- Verify camera is not in use by another application
- Check browser console for errors (F12)

## Project Structure

```
Video streaming/
├── app.py               # Main Flask application
├── requirements.txt     # Python dependencies
├── templates/
│   └── index.html      # Web interface
├── README.md           # This file
└── .gitignore          # Git ignore rules
```

## Performance Tips

- Use lower resolution (640x480) for better performance on slower networks
- Reduce frame rate if experiencing lag
- Use H.264 or VP9 codecs for better compression (requires additional setup)

## Security Notes

- This application streams video without authentication
- For production use, add HTTPS and authentication
- Run on localhost or trusted networks only

## Future Enhancements

- [ ] Add authentication/authorization
- [ ] Support multiple camera streams
- [ ] Add recording functionality
- [ ] Implement adaptive bitrate streaming
- [ ] Add RTSP/WebRTC support
- [ ] Cross-platform desktop application

## License

MIT License - Feel free to use and modify as needed.

## Support

For issues or questions, check the troubleshooting section or review the logs in the console.
