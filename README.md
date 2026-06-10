# GTA V Autonomous Driving with Python

A learning-focused project that explores Python programming, computer vision, automation, and artificial intelligence through autonomous vehicle control in Grand Theft Auto V.

## Overview

This project is being developed as a hands-on learning platform to study:

* Python programming
* Computer Vision with OpenCV
* Real-time screen capture and image processing
* Game automation and control
* Autonomous driving algorithms
* Machine Learning and AI
* Reinforcement Learning

The long-term goal is to create an autonomous driving agent capable of navigating vehicles inside GTA V using visual input from the game.

---

## Current Features

### Screen Capture

Captures the GTA V game window in real-time using Python.

### Image Processing

Processes captured frames using OpenCV:

* Grayscale conversion
* Edge detection (Canny)
* Region of Interest (ROI) masking

### Lane Detection Pipeline

Detects road lane candidates using:

* Canny Edge Detection
* Polygon Region of Interest
* Probabilistic Hough Transform (`cv2.HoughLinesP`)

### Vehicle Control Research

Investigating different approaches for controlling GTA V:

* Keyboard input simulation
* DirectInput
* Virtual Xbox Controller (planned)

---

## Current Processing Pipeline

```text
Game Screen
     ↓
Screen Capture
     ↓
Grayscale Conversion
     ↓
Canny Edge Detection
     ↓
Region of Interest (ROI)
     ↓
Hough Line Detection
     ↓
Lane Detection
```

---

## Technologies Used

### Python

Primary development language.

### OpenCV

Used for image processing and computer vision tasks.

### NumPy

Efficient numerical operations and image manipulation.

### Pillow (PIL)

Screen capture functionality.

### Future Technologies

* MSS (high-performance screen capture)
* vgamepad
* PyTorch
* Stable-Baselines3
* YOLO
* Reinforcement Learning frameworks

---

## Project Structure

```text
project/
│
├── main.py
├── directkeys.py
├── README.md
│
└── future/
    ├── vision/
    ├── control/
    ├── ai/
    └── training/
```

Planned future structure:

```text
gta-autonomous-driver/
│
├── main.py
│
├── vision/
│   ├── capture.py
│   ├── roi.py
│   ├── edge_detector.py
│   ├── lane_detector.py
│   └── vehicle_detector.py
│
├── control/
│   ├── keyboard_controller.py
│   ├── gamepad_controller.py
│   └── steering_controller.py
│
├── ai/
│   ├── imitation_learning.py
│   ├── reinforcement_learning.py
│   └── agent.py
│
├── utils/
│   └── config.py
│
└── tests/
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/gta-autonomous-driving-python.git
cd gta-autonomous-driving-python
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install numpy opencv-python pillow
```

---

## Running

Start GTA V and enter a vehicle.

Run:

```bash
python main.py
```

The application will:

1. Capture the game screen
2. Detect edges
3. Apply a road region mask
4. Detect lane line candidates
5. Display processed output

Press:

```text
Q
```

to exit.

---

## Learning Objectives

This project is intentionally developed step-by-step to learn:

### Phase 1

* Python Fundamentals
* OpenCV Basics
* Screen Capture

### Phase 2

* Lane Detection
* Vehicle Detection
* Feature Extraction

### Phase 3

* Vehicle Control
* PID Steering Controllers
* Autonomous Navigation Logic

### Phase 4

* Machine Learning
* Behavioral Cloning
* Imitation Learning

### Phase 5

* Reinforcement Learning
* Self-Driving Agents
* Deep Neural Networks

---

## Roadmap

### Short Term

* [x] Screen capture
* [x] Grayscale conversion
* [x] Canny edge detection
* [x] ROI masking
* [x] Hough line detection
* [ ] Lane visualization
* [ ] Steering angle estimation

### Medium Term

* [ ] Virtual Xbox controller integration
* [ ] Real-time steering control
* [ ] Vehicle tracking
* [ ] Obstacle detection

### Long Term

* [ ] End-to-end autonomous driving
* [ ] Deep learning lane detection
* [ ] Reinforcement learning agent
* [ ] Full self-driving vehicle in GTA V

---

## Educational Disclaimer

This project is intended for educational and research purposes.

The focus is on learning:

* Python programming
* Computer vision
* Control systems
* Artificial intelligence

through experimentation in a virtual environment.

---

## References

* OpenCV Documentation
* NumPy Documentation
* GTA V
* Canny Edge Detection
* Hough Line Transform
* Reinforcement Learning Literature

---

## License

This project is released under the MIT License.
