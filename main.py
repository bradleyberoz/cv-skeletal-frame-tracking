import cv2
import sys
import time
from pose_tracker import PoseTracker

def main():
    print("Initializing camera and pose tracker...")
    
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open camera")
        return
    
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    cap.set(cv2.CAP_PROP_FPS, 30)
    
    # Initialize pose tracker
    pose_tracker = PoseTracker()
    
    # Use standard dimensions that work reliably
    width = 640
    height = 480
    fps = 20.0
    
    print(f"Using standard dimensions: {width}x{height} @ {fps}fps")
    
    fourcc = cv2.VideoWriter_fourcc(*'MJPG')
    out = cv2.VideoWriter('output.avi', fourcc, fps, (width, height))
    
    if not out.isOpened():
        print("Error: Could not open video writer")
        cap.release()
        return
    
    print("Camera and pose tracker initialized successfully!")
    print("Recording will start in 3 seconds...")
    time.sleep(3)
    print("Recording started! Move around for 10 seconds to see skeletal tracking...")
    
    start_time = time.time()
    recording_duration = 10
    
    while True:
        ret, frame = cap.read()
        
        if not ret:
            print("Error: Could not read frame")
            break
        
        # Process frame for pose tracking
        annotated_frame, pose_detected = pose_tracker.process_frame(frame)
        
        # Resize frame to match video writer dimensions
        frame_resized = cv2.resize(annotated_frame, (width, height))
        out.write(frame_resized)
        
        # Show live preview with skeletal tracking
        cv2.imshow('Skeletal Tracking - Recording...', annotated_frame)
        
        elapsed_time = time.time() - start_time
        if elapsed_time >= recording_duration:
            print("Recording complete!")
            break
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Recording stopped by user")
            break
    
    cap.release()
    out.release()
    pose_tracker.close()
    cv2.destroyAllWindows()
    print(f"Video with skeletal tracking saved as 'output.avi' in the current directory")

if __name__ == "__main__":
    main()