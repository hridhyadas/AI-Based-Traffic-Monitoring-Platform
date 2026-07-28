# AI-Traffic-Monitoring-and-Pollution-Prediction-Platform

> Real-time traffic analysis, pollution monitoring, and intelligent signal control using AI and IoT.

## Features

- **Traffic Analysis** - Vehicle counting, speed estimation, flow monitoring
- **Pollution Monitoring** - Air quality detection and AQI calculation
- **Smart Signals** - AI-powered adaptive traffic signal control
- **Real-time Dashboard** - Interactive web interface with charts and maps
- **Multi-Modal Support** - Integration with camera, ESP32, and MQTT sensors

## Tech Stack

- **Backend**: Python, Flask
- **AI/ML**: OpenCV, YOLO, Scikit-learn
- **Database**: SQLite
- **Frontend**: HTML, CSS, JavaScript, Chart.js
- **Hardware**: ESP32, MQ-135 sensor
- **Communication**: MQTT

## Installation

### Prerequisites

- Python 3.8+
- OpenCV
- YOLO model files

### Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd AI-Traffic-Monitoring-Platform
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Download YOLO model files to `models/` directory:
   - `yolov8s.pt`
   - `yolov8s.onnx`

4. Run the Flask application:
   ```bash
   python web_dashboard/app.py
   ```

5. Open the dashboard in your browser:
   [http://localhost:5000](http://localhost:5000)

## Usage

### Processing a Video

```bash
python main.py --video static/videos/traffic.mp4 --output static/videos/traffic_output.mp4
```

### Running Backend Services

```bash
# Start MQTT client
python traffic_analyzer.py

# Start ESP32 sensor reader
python esp32_reader.py
```

## System Architecture

```
[Hardware] Camera/ESP32 -> [Ingestion] traffic_analyzer.py -> [Processing] yolov8_detector.py -> [Database] models.db -> [Frontend] web_dashboard/app.py
```

## Testing

### Verify Installation

```bash
python -c "import cv2; print('OpenCV version:', cv2.__version__)"
```

### Run Unit Tests

```bash
python -m unittest test_detector.py
```

## Configuration

Edit `config.py` to customize:
- Video paths
- Camera sources
- Model parameters
- Database credentials

## File Structure

```
AI-Traffic-Monitoring-Platform/
├── web_dashboard/          # Flask application
│   ├── app.py
│   ├── static/
│   │   ├── css/
│   │   ├── js/
│   │   └── videos/
│   └── templates/
├── models/                 # YOLO model files
├── traffic_analyzer.py     # Traffic detection
├── pollution_sensor.py     # Pollution detection
├── esp32_reader.py         # ESP32 sensor integration
└── config.py               # Configuration
```

## License

Private project - All rights reserved

## Support

For issues or questions, please open an issue in the repository.

## Acknowledgments

- YOLOv8 by Ultralytics
- Flask framework
- OpenCV library

---

*Smart Traffic & Pollution Monitoring System | Developed for a Smarter, Cleaner City*
