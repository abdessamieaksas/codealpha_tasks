# YOLO + DeepSORT Object Detection & Tracking

A real-time object detection and tracking application built with YOLOv8 and DeepSORT. This application detects objects in video feeds and assigns unique IDs to track them across frames.

## Features

- **Real-time Object Detection** - Uses YOLOv8 nano model for fast and accurate object detection
- **Multi-Object Tracking** - Implements DeepSORT algorithm to maintain consistent IDs across frames
- **Bounding Box Visualization** - Displays detection confidence scores and tracking IDs
- **Video File Support** - Process video files with frame-by-frame analysis
- **Lightweight Model** - Uses YOLOv8n (nano) for efficient inference

## Project Structure

```
├── app.py                 # Main application script
├── yolov8n.pt            # YOLOv8 nano pre-trained weights
├── test1.mp4             # Sample video file for testing
└── README.md             # Project documentation
```

## Requirements

- Python 3.8 or higher
- Windows/Linux/macOS

## Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| opencv-python | 4.x | Video capture and frame processing |
| ultralytics | Latest | YOLOv8 object detection |
| deep-sort-realtime | Latest | Multi-object tracking |

## Installation

1. **Clone or download the repository:**
   ```bash
   cd Task2
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   source venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies:**
   ```bash
   pip install opencv-python ultralytics deep-sort-realtime
   ```

4. **Verify model file exists:**
   - Ensure `yolov8n.pt` is in the project directory
   - If missing, it will be auto-downloaded on first run

## Usage

1. **Prepare your video file:**
   - Replace `test1.mp4` with your own video file
   - Update the path in line 11 of `app.py` if needed

2. **Run the application:**
   ```bash
   python app.py
   ```

3. **Controls:**
   - Press `q` to quit the application

4. **Output:**
   - Green bounding boxes with confidence scores (YOLO detections)
   - Blue bounding boxes with tracking IDs (DeepSORT tracks)

## How It Works

1. **Detection Phase**: YOLOv8 model analyzes each frame to detect objects
2. **Tracking Phase**: DeepSORT processes detections and maintains consistent track IDs
3. **Visualization**: Results are rendered with bounding boxes and labels
4. **Loop**: Process continues until video ends or user presses 'q'

## Configuration

You can customize the tracking behavior by modifying the DeepSORT parameters:

```python
tracker = DeepSort(max_age=30)  # Frames to keep track without detection
```

Adjust `max_age` to control how long tracks are maintained without new detections.

## Performance Notes

- **YOLOv8n (nano)**: Lightweight, ~3M parameters, ideal for real-time processing
- **Processing Speed**: Depends on video resolution and hardware
- **GPU Support**: Accelerate inference by using GPU (CUDA) if available

## Technologies Used

- **YOLOv8** - State-of-the-art object detection
- **DeepSORT** - Deep learning based multi-object tracker
- **OpenCV** - Video processing and visualization
- **Python** - Core programming language

## Resources

- [YOLOv8 Documentation](https://docs.ultralytics.com/)
- [DeepSORT Paper](https://arxiv.org/abs/1703.07402)
- [OpenCV Documentation](https://docs.opencv.org/)
- [Ultralytics GitHub](https://github.com/ultralytics/ultralytics)

## GitHub Setup

To add this project to GitHub:

1. **Initialize Git:**
   ```bash
   git init
   ```

2. **Create .gitignore:**
   ```bash
   # Add this to .gitignore
   venv/
   __pycache__/
   *.pyc
   .DS_Store
   test1.mp4
   ```

3. **Add and commit files:**
   ```bash
   git add .
   git commit -m "Initial commit: YOLO + DeepSORT object tracking"
   ```

4. **Add remote and push:**
   ```bash
   git remote add origin https://github.com/yourusername/yourrepo.git
   git branch -M main
   git push -u origin main
   ```

## Notes

- The model weights file (`yolov8n.pt`) is large; consider adding to `.gitignore`
- Video files should be included in `.gitignore` to save repository space
- For production, consider adding error handling and logging

## License

Specify your license here (MIT, Apache 2.0, etc.)

## Author

Your Name/Organization

## Support

For issues or questions, please create an issue on the GitHub repository.
