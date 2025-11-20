# YOLOv8 Webcam Detection with FastAPI

A real-time object detection application using YOLOv8 and FastAPI. This project captures video from your webcam and performs object detection using the YOLOv8 model.

## Features

- 🎥 Real-time webcam streaming
- 🔍 YOLOv8-based object detection
- 🌐 Web interface for viewing results
- 🔄 Toggle detection on/off
- 🚀 FastAPI REST API
- 📊 Health check endpoint

## Prerequisites

- Python 3.8 or higher
- Webcam connected to your computer
- pip (Python package manager)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Bahromiddin-0256/yolov8_usage.git
cd yolov8_usage
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

**Note:** On first run, YOLOv8 will automatically download the `yolov8n.pt` model file (~6MB).

## Usage

### Running the Application

Start the FastAPI server:
```bash
python main.py
```

Or use uvicorn directly:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

The application will be available at: `http://localhost:8000`

### Accessing the Web Interface

1. Open your web browser
2. Navigate to `http://localhost:8000`
3. You'll see the live webcam feed with object detection
4. Use the buttons to toggle detection on/off

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Main web interface |
| `/video_feed` | GET | Raw webcam stream (no detection) |
| `/video_feed_with_detection` | GET | Webcam stream with YOLOv8 detection |
| `/health` | GET | Health check and status |

### Health Check Example

```bash
curl http://localhost:8000/health
```

Response:
```json
{
  "status": "healthy",
  "model_loaded": true,
  "camera_available": true
}
```

## Project Structure

```
yolov8_usage/
├── main.py              # FastAPI application with YOLOv8 integration
├── requirements.txt     # Python dependencies
├── .gitignore          # Git ignore file
└── README.md           # This file
```

## Dependencies

- **FastAPI**: Modern web framework for building APIs
- **Ultralytics**: YOLOv8 implementation
- **OpenCV**: Computer vision and webcam access
- **Uvicorn**: ASGI server for FastAPI
- **NumPy**: Numerical computing
- **Pillow**: Image processing

## How It Works

1. **Webcam Capture**: OpenCV captures frames from your webcam
2. **YOLOv8 Detection**: Each frame is processed by YOLOv8 for object detection
3. **Visualization**: Detected objects are annotated with bounding boxes and labels
4. **Streaming**: Processed frames are streamed to the browser in real-time
5. **Web Interface**: FastAPI serves an HTML interface for viewing the stream

## YOLOv8 Models

The application uses `yolov8n.pt` (YOLOv8 Nano) by default for faster inference. You can switch to other models:

- `yolov8n.pt` - Nano (fastest, less accurate)
- `yolov8s.pt` - Small
- `yolov8m.pt` - Medium
- `yolov8l.pt` - Large
- `yolov8x.pt` - Extra Large (slowest, most accurate)

To use a different model, modify line 26 in `main.py`:
```python
model = YOLO('yolov8s.pt')  # Change to desired model
```

## Troubleshooting

### Webcam Not Found
- Ensure your webcam is connected and not being used by another application
- Check camera permissions in your operating system
- Try changing the camera index in `main.py` from `0` to `1` or `2`

### Slow Performance
- Use a smaller YOLOv8 model (nano or small)
- Reduce frame resolution
- Close other applications using the camera or GPU

### Module Not Found
- Ensure you've activated your virtual environment
- Install all requirements: `pip install -r requirements.txt`

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Acknowledgments

- [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics) - Object detection model
- [FastAPI](https://fastapi.tiangolo.com/) - Web framework
- [OpenCV](https://opencv.org/) - Computer vision library