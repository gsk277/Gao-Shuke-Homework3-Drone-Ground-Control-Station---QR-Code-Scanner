# Software Requirements Specification (SRS)

## Drone Ground Control Station - QR Code Scanning System

### 1. Introduction

#### 1.1 Purpose
This document describes the software requirements specification for the "Drone Ground Control Station" software system. The system is a desktop application that scans and decodes QR codes through a camera in real-time, and executes corresponding drone control commands based on the decoded results.

#### 1.2 Scope
This system simulates a simple drone ground control station with the following main features:
- Real-time video stream capture and display
- Automatic QR code detection and decoding
- Command parsing and execution response
- Visual user interface

#### 1.3 Definitions, Acronyms, and Abbreviations
- **QR Code**: Quick Response Code
- **SRS**: Software Requirements Specification
- **UI**: User Interface
- **FPS**: Frames Per Second

#### 1.4 References
- OpenCV Official Documentation
- Python 3.x Official Documentation

---

### 2. Overall Description

#### 2.1 Product Perspective
This system serves as a ground station simulation program for drone control systems, providing a low-cost, easy-to-implement validation platform for developing and testing QR code-based drone control command systems.

#### 2.2 Product Functions
1. **Real-time Video Capture**: Capture real-time video stream from the default camera
2. **QR Code Detection**: Real-time detection and localization of QR codes in video stream
3. **Command Parsing**: Decode QR code content and identify control commands
4. **Command Response**: Execute corresponding console output responses based on decoded content
5. **Visual Feedback**: Draw QR code bounding boxes and status information on the video frame

#### 2.3 User Characteristics
- Target Users: Drone developers, software testers
- Technical Requirements: Basic computer operation skills
- Operating Environment: Windows/Linux/macOS desktop system with camera

#### 2.4 Operating Environment
- **Operating System**: Windows 10/11, Linux, macOS
- **Programming Language**: Python 3.x (recommended 3.8 or above)
- **Core Dependency**: opencv-python >= 4.8.0
- **Hardware Requirements**: 
  - At least 1GB RAM
  - Available camera device
  - Display environment supporting OpenCV

---

### 3. Functional Requirements

#### 3.1 Real-time Video Stream
- **FR-1**: The system must be able to access and open the default camera device
- **FR-2**: The system must capture and display video stream at a smooth frame rate (≥15 FPS recommended)
- **FR-3**: The system must display the camera feed in real-time in the main window
- **FR-4**: The system must provide an exit mechanism (press 'q' to exit)

#### 3.2 QR Code Recognition
- **FR-5**: The system must use cv2.QRCodeDetector() for QR code detection and decoding
- **FR-6**: The system must scan for QR codes in every video frame
- **FR-7**: The system must draw a prominent bounding box (green) around detected QR codes
- **FR-8**: The system must display the decoded text content next to the QR code

#### 3.3 Command Parsing and Response
- **FR-9**: The system must print all successfully decoded QR code content to the console
- **FR-10**: When QR code content exactly matches "start_flying", the system must print "[INFO] Command received: Start flying!"
- **FR-11**: When QR code content exactly matches "stop_flying", the system must print "[INFO] Command received: Stop flying!"
- **FR-12**: The system must display the last received command in the UI status bar

#### 3.4 User Interface
- **FR-13**: The system must display a video window with a title
- **FR-14**: The system must display the application title at the top of the frame
- **FR-15**: The system must display a status bar at the bottom of the frame, including the last received command and time information

---

### 4. Non-Functional Requirements

#### 4.1 Performance Requirements
- **NFR-1**: Video processing latency should be less than 200 milliseconds
- **NFR-2**: QR code detection and decoding should complete within 100 milliseconds
- **NFR-3**: Application startup time should be less than 3 seconds
- **NFR-4**: Memory usage should remain reasonable (<500MB)

#### 4.2 Usability Requirements
- **NFR-5**: The user interface should be simple and intuitive, requiring no additional training
- **NFR-6**: Error messages should be clear and specific for easy understanding and troubleshooting
- **NFR-7**: The system should provide real-time visual feedback to inform users of current status

#### 4.3 Reliability Requirements
- **NFR-8**: When the camera cannot be opened, the system should provide a clear error message and exit safely
- **NFR-9**: When video frame reading fails, the system should handle the exception and notify the user
- **NFR-10**: The program should properly release all resources (camera, windows) upon exit

#### 4.4 Compatibility Requirements
- **NFR-11**: The system should support Windows, Linux, and macOS operating systems
- **NFR-12**: The system should be compatible with Python 3.8 and above
- **NFR-13**: The system should support most USB camera devices

#### 4.5 Security Requirements
- **NFR-14**: The system should not store or transmit any video data
- **NFR-15**: The system processes QR code information locally only, without network communication

---

### 5. External Interface Requirements

#### 5.1 User Interfaces
- **Display Interface**: OpenCV-created GUI window displaying real-time video and status information
- **Input Interface**: Keyboard input ('q' key to exit the program)

#### 5.2 Hardware Interfaces
- **Camera Interface**: Access the default camera device (device index 0) through OpenCV's VideoCapture class
- **Display Interface**: Requires a graphical display environment to render OpenCV windows

#### 5.3 Software Interfaces
- **OpenCV Library**: Used for video capture, image processing, and QR code detection
  - cv2.VideoCapture(): Video stream capture
  - cv2.QRCodeDetector(): QR code detection and decoding
  - cv2.imshow(): Video display
  - cv2.waitKey(): Keyboard input handling

---

### 6. Constraints

#### 6.1 Technical Constraints
- Must use Python 3.x programming language
- Must use opencv-python as the core library
- QR code detection must be implemented using cv2.QRCodeDetector()

#### 6.2 Development Constraints
- Project code should follow PEP 8 Python coding standards
- Project should include a complete dependency management file (requirements.txt)
- Project should provide clear documentation

---

### 7. Acceptance Criteria

1. The program can successfully open the camera and display real-time video stream
2. The program can accurately detect and decode QR codes in the video
3. The program can correctly identify "start_flying" and "stop_flying" commands and output corresponding information
4. The UI interface can clearly display video frames, QR code bounding boxes, and status information
5. The program can exit normally and release all resources
6. All dependencies can be correctly installed via requirements.txt

---

**Document Version**: 1.0  
**Created Date**: 2026-05-12  
**Last Updated**: 2026-05-12
