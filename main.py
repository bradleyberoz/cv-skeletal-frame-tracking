import cv2
import sys
import time

def main():
    print("Initializing camera...")
    
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open camera")
        return
    
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    cap.set(cv2.CAP_PROP_FPS, 30)
    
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
    
    print("Camera opened successfully!")
    print("Recording will start in 3 seconds...")
    time.sleep(3)
    print("Recording started! Move around for 10 seconds...")
    
    start_time = time.time()
    recording_duration = 10
    
    while True:
        ret, frame = cap.read()
        
        if not ret:
            print("Error: Could not read frame")
            break
        
        # Resize frame to match video writer dimensions
        frame_resized = cv2.resize(frame, (width, height))
        out.write(frame_resized)
        cv2.imshow('Recording...', frame)
        
        elapsed_time = time.time() - start_time
        if elapsed_time >= recording_duration:
            print("Recording complete!")
            break
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Recording stopped by user")
            break
    
    cap.release()
    out.release()
    cv2.destroyAllWindows()
    print(f"Video saved as 'output.avi' in the current directory")

if __name__ == "__main__":
    main()