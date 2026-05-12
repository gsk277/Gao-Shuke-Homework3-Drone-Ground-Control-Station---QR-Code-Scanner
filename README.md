# Drone Ground Control Station - QR Code Scanner

A desktop application that scans QR codes through a camera in real-time and executes corresponding drone control commands.

## Features

- Real-time video stream from default camera
- Automatic QR code detection and decoding
- Command parsing for drone control:
  - `start_flying` - Triggers flight start command
  - `stop_flying` - Triggers flight stop command
- Visual feedback with QR code bounding boxes
- Status bar displaying the last received command

## Prerequisites

- Python 3.8 or above
- A working camera device
- Windows, Linux, or macOS

## Installation

1. Clone the repository:
```bash
git clone <your-repository-url>
cd <repository-name>
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the application:
```bash
python app.py
```

Press `q` to exit the application.

## QR Code Commands

| QR Code Content | Action |
|----------------|--------|
| `start_flying` | Prints "[INFO] Command received: Start flying!" |
| `stop_flying` | Prints "[INFO] Command received: Stop flying!" |

## Project Structure

```
├── app.py              # Main application code
├── requirements.txt    # Python dependencies
├── SRS.md              # Software Requirements Specification
├── backlog.md          # Project Backlog and Time Estimation
└── ui_prototype.png    # UI Prototype Design
```

## Technologies

- **Python 3.x** - Programming language
- **OpenCV (opencv-python)** - Computer vision library for video capture and QR code detection

## Development

### Git Workflow

```bash
# Initialize repository
git init

# First commit - core code
git add app.py requirements.txt
git commit -m "feat: add core drone control station application and dependencies"

# Second commit - documentation
git add SRS.md backlog.md
git commit -m "docs: add software requirements specification and project backlog"

# Create feature branch for UI prototype
git checkout -b feature/ui-prototype
git add ui_prototype.png
git commit -m "feat: add UI prototype design"

# Merge back to main
git checkout main
git merge feature/ui-prototype
```

## License

This project is created for educational purposes.
