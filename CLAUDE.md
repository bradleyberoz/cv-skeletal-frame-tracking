# Computer Vision Skeletal Tracking Project

## Project Overview
A simple computer vision application that tracks human movement through a camera, creates skeletal frames of detected persons, records for 10 seconds, and outputs a video with the skeletal overlay.

## MVP Requirements
- Launch camera feed
- Detect and track human pose/skeleton in real-time
- Record video for exactly 10 seconds
- Output video file with skeletal frame overlay
- Simple, minimal implementation for side project use

## Technology Stack
- **Language**: Python
- **Computer Vision**: OpenCV for camera handling and video processing
- **Pose Detection**: MediaPipe (Google's solution) for human pose estimation
- **Video Processing**: OpenCV for recording and saving video files

## Key Dependencies
```
opencv-python
mediapipe
numpy
```

## Core Components Needed

### 1. Camera Interface
- Initialize camera capture
- Handle camera permissions and errors
- Set appropriate resolution and frame rate

### 2. Pose Detection Engine  
- Use MediaPipe Pose solution for skeletal tracking
- Extract 33 key body landmarks
- Convert landmarks to drawable skeleton connections

### 3. Video Recording System
- Capture frames with skeletal overlay
- Record for exactly 10 seconds
- Save to video file (MP4 format)

### 4. Skeletal Rendering
- Draw pose landmarks as points
- Connect landmarks with lines to form skeleton
- Use distinct colors for visibility

## Application Flow
1. Initialize camera and pose detection
2. Start video recording
3. For 10 seconds:
   - Capture frame
   - Detect pose landmarks
   - Draw skeleton overlay
   - Add frame to video
4. Save video file
5. Display completion message with output file location

## File Structure
```
feel-best-tech/
├── CLAUDE.md
├── main.py              # Main application entry point
├── pose_tracker.py      # Pose detection and skeletal rendering
├── video_recorder.py    # Video capture and saving
└── requirements.txt     # Dependencies
```

## Implementation Notes
- Keep it simple - this is an MVP side project
- Focus on functionality over polish
- Use MediaPipe's pre-trained models (no custom training needed)
- Handle basic error cases (no camera, no person detected)
- Output video should be viewable in standard video players

## Success Criteria
- Camera launches successfully
- Person in frame gets skeleton overlay in real-time
- 10-second video is recorded and saved
- Output video plays back with skeletal tracking visible
- Simple, single-command execution

## Technical Considerations
- MediaPipe provides robust pose detection out-of-the-box
- OpenCV handles camera operations efficiently
- Keep frame processing lightweight for real-time performance
- Use standard video codecs for compatibility