import cv2

# Open the video
cap = cv2.VideoCapture("datasets/traffic_videos/sample.mp4")

# Check if the video opened
if not cap.isOpened():
    print("Error: Cannot open video.")
    exit()

while True:
    # Read one frame
    success, frame = cap.read()

    # If there are no more frames, stop
    if not success:
        print("Video finished.")
        break

    # Show the current frame
    cv2.imshow("Traffic Video", frame)

    # Press 'q' to quit
    if cv2.waitKey(25) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()