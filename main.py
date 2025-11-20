from fastapi import FastAPI, Response
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
import cv2
from ultralytics import YOLO
import numpy as np
from typing import Generator
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="YOLOv8 Webcam Detection API",
    description="Real-time object detection using YOLOv8 and webcam",
    version="1.0.0"
)

# Initialize YOLO model (will download on first run)
try:
    model = YOLO('yolov8n.pt')  # Using nano model for faster inference
    logger.info("YOLOv8 model loaded successfully")
except Exception as e:
    logger.error(f"Failed to load YOLO model: {e}")
    model = None

# Global variable for webcam
camera = None


def get_camera():
    """Get or create webcam capture object"""
    global camera
    if camera is None or not camera.isOpened():
        camera = cv2.VideoCapture(0)
        if not camera.isOpened():
            logger.error("Failed to open webcam")
            return None
    return camera


def generate_frames() -> Generator[bytes, None, None]:
    """Generate frames from webcam without detection"""
    cam = get_camera()
    if cam is None:
        return
    
    while True:
        success, frame = cam.read()
        if not success:
            logger.warning("Failed to read frame from webcam")
            break
        
        # Encode frame as JPEG
        ret, buffer = cv2.imencode('.jpg', frame)
        if not ret:
            continue
        
        frame_bytes = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')


def generate_frames_with_detection() -> Generator[bytes, None, None]:
    """Generate frames from webcam with YOLOv8 detection"""
    if model is None:
        logger.error("Model not loaded")
        return
    
    cam = get_camera()
    if cam is None:
        return
    
    while True:
        success, frame = cam.read()
        if not success:
            logger.warning("Failed to read frame from webcam")
            break
        
        # Run YOLOv8 inference
        results = model(frame, verbose=False)
        
        # Visualize results on frame
        annotated_frame = results[0].plot()
        
        # Encode frame as JPEG
        ret, buffer = cv2.imencode('.jpg', annotated_frame)
        if not ret:
            continue
        
        frame_bytes = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')


@app.get("/", response_class=HTMLResponse)
async def home():
    """Serve the main HTML page"""
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>YOLOv8 Webcam Detection</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 1200px;
                margin: 0 auto;
                padding: 20px;
                background-color: #f0f0f0;
            }
            h1 {
                color: #333;
                text-align: center;
            }
            .container {
                display: flex;
                flex-direction: column;
                align-items: center;
                gap: 20px;
            }
            .video-container {
                background: white;
                padding: 20px;
                border-radius: 10px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            }
            img {
                max-width: 100%;
                height: auto;
                border-radius: 5px;
            }
            .controls {
                display: flex;
                gap: 10px;
                flex-wrap: wrap;
                justify-content: center;
            }
            button {
                padding: 10px 20px;
                font-size: 16px;
                cursor: pointer;
                background-color: #007bff;
                color: white;
                border: none;
                border-radius: 5px;
                transition: background-color 0.3s;
            }
            button:hover {
                background-color: #0056b3;
            }
            button:active {
                background-color: #004085;
            }
            .info {
                background: white;
                padding: 15px;
                border-radius: 10px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
                max-width: 800px;
            }
        </style>
    </head>
    <body>
        <h1>YOLOv8 Webcam Object Detection</h1>
        <div class="container">
            <div class="video-container">
                <img id="video-feed" src="/video_feed_with_detection" alt="Webcam Feed" width="640">
            </div>
            <div class="controls">
                <button onclick="switchFeed('with')">Detection ON</button>
                <button onclick="switchFeed('without')">Detection OFF</button>
            </div>
            <div class="info">
                <h2>About</h2>
                <p>This application uses YOLOv8 (You Only Look Once version 8) for real-time object detection.</p>
                <p><strong>Features:</strong></p>
                <ul>
                    <li>Real-time webcam feed</li>
                    <li>Object detection with bounding boxes</li>
                    <li>Toggle detection on/off</li>
                </ul>
                <p><strong>API Endpoints:</strong></p>
                <ul>
                    <li><code>GET /</code> - This page</li>
                    <li><code>GET /video_feed</code> - Raw webcam feed</li>
                    <li><code>GET /video_feed_with_detection</code> - Webcam feed with YOLOv8 detection</li>
                    <li><code>GET /health</code> - Health check endpoint</li>
                </ul>
            </div>
        </div>
        <script>
            function switchFeed(mode) {
                const img = document.getElementById('video-feed');
                if (mode === 'with') {
                    img.src = '/video_feed_with_detection?' + new Date().getTime();
                } else {
                    img.src = '/video_feed?' + new Date().getTime();
                }
            }
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)


@app.get("/video_feed")
async def video_feed():
    """Stream raw webcam feed without detection"""
    return StreamingResponse(
        generate_frames(),
        media_type="multipart/x-mixed-replace; boundary=frame"
    )


@app.get("/video_feed_with_detection")
async def video_feed_with_detection():
    """Stream webcam feed with YOLOv8 object detection"""
    return StreamingResponse(
        generate_frames_with_detection(),
        media_type="multipart/x-mixed-replace; boundary=frame"
    )


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "model_loaded": model is not None,
        "camera_available": get_camera() is not None
    }


@app.on_event("shutdown")
async def shutdown_event():
    """Release webcam on shutdown"""
    global camera
    if camera is not None:
        camera.release()
        logger.info("Camera released")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
