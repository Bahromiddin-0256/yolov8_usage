# Quick Start Guide

This guide will help you get the YOLOv8 webcam detection application running quickly.

## Prerequisites Check

Before you begin, make sure you have:
- [ ] Python 3.8+ installed
- [ ] A working webcam
- [ ] pip installed

## Step-by-Step Setup

### 1. Create a Virtual Environment (Recommended)

**On Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- FastAPI and Uvicorn (web framework and server)
- Ultralytics YOLOv8 (object detection)
- OpenCV (webcam access)
- Other supporting libraries

**Note:** The first time you run the application, YOLOv8 will automatically download the model weights (~6MB).

### 3. Run the Application

```bash
python main.py
```

Or with more control:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

You should see output like:
```
INFO:     Started server process [12345]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### 4. Access the Web Interface

1. Open your web browser
2. Go to: http://localhost:8000
3. Allow webcam access if prompted
4. You should see your webcam feed with object detection!

## Using the Application

### Main Interface
- The main page shows your webcam feed with real-time object detection
- Detected objects are highlighted with bounding boxes and labels
- Confidence scores are shown for each detection

### Controls
- **Detection ON**: Shows webcam feed with YOLOv8 object detection
- **Detection OFF**: Shows raw webcam feed without processing

### API Endpoints

Test the API directly:

```bash
# Check health status
curl http://localhost:8000/health

# Access raw video feed
curl http://localhost:8000/video_feed

# Access video feed with detection
curl http://localhost:8000/video_feed_with_detection
```

## Common Issues and Solutions

### "Camera not found" error
1. Check if your webcam is connected
2. Try closing other applications using the camera
3. On Linux, you may need to grant camera permissions
4. Try changing camera index in `main.py` (line 37): `cv2.VideoCapture(1)` instead of `0`

### Slow performance
1. Use a smaller YOLOv8 model (already using 'yolov8n.pt' - the smallest)
2. Close other resource-intensive applications
3. Reduce webcam resolution
4. Consider using a GPU if available

### Import errors
1. Make sure your virtual environment is activated
2. Reinstall dependencies: `pip install -r requirements.txt`
3. Check Python version: `python --version` (should be 3.8+)

## Advanced Configuration

### Changing YOLOv8 Model

Edit `main.py` line 26 to use a different model:

```python
# Faster, less accurate
model = YOLO('yolov8n.pt')  # Nano (current)

# Balanced
model = YOLO('yolov8s.pt')  # Small
model = YOLO('yolov8m.pt')  # Medium

# Slower, more accurate
model = YOLO('yolov8l.pt')  # Large
model = YOLO('yolov8x.pt')  # Extra Large
```

### Changing Port

Edit `main.py` line 250 or use uvicorn directly:

```bash
uvicorn main:app --host 0.0.0.0 --port 8080
```

### Running in Production

For production deployment, consider:

```bash
# Use multiple workers
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4

# Behind a reverse proxy (nginx, traefik, etc.)
# Set --proxy-headers flag
uvicorn main:app --host 127.0.0.1 --port 8000 --proxy-headers
```

## Testing

Run the structure validation test:

```bash
python test_structure.py
```

This validates:
- All required files exist
- Python syntax is correct
- Required dependencies are listed
- Main components are present

## Next Steps

- Explore the API documentation at http://localhost:8000/docs
- Modify the HTML interface to suit your needs
- Add custom object detection logic
- Integrate with other services

## Need Help?

- Check the main README.md for more details
- Review the FastAPI documentation: https://fastapi.tiangolo.com/
- Review YOLOv8 documentation: https://docs.ultralytics.com/
