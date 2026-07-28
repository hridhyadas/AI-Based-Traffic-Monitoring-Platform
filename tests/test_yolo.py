import cv2
from ultralytics import YOLO

# Load YOLO model
model = YOLO("models/yolov8n.pt")

# Vehicle classes for this project
VEHICLE_CLASSES = [
    "car",
    "bus",
    "truck",
    "motorcycle",
    "bicycle"
]

# Open the traffic video
cap = cv2.VideoCapture("datasets/traffic_videos/sample.mp4")

# Check if video opened successfully
if not cap.isOpened():
    print("Error: Cannot open video.")
    exit()

while True:

    # Read one frame from the video
    success, frame = cap.read()

    if not success:
        print("Video finished.")
        break

    # Run YOLO on the current frame
    results = model(frame)

    # Loop through all detected objects
    for box in results[0].boxes:

        # Get class ID
        class_id = int(box.cls[0])

        # Get confidence score
        confidence = float(box.conf[0])

        # Ignore weak detections
        if confidence < 0.5:
            continue

        # Convert class ID to class name
        class_name = model.names[class_id]

        # Ignore non-vehicle objects
        if class_name not in VEHICLE_CLASSES:
            continue

        # Get bounding box coordinates
        x1, y1, x2, y2 = map(int, box.xyxy[0])

        # Create label
        label = f"{class_name} {confidence:.2f}"

        # Draw bounding box
        cv2.rectangle(
            frame,
            (x1, y1),          # Top-left corner
            (x2, y2),          # Bottom-right corner
            (0, 255, 0),       # Green color
            2                  # Thickness
        )

        # Draw label above the rectangle
        cv2.putText(
            frame,
            label,
            (x1, y1 - 10),                 # 10 pixels above the rectangle
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0, 255, 0),
            2
        )

        # Print details in terminal
        print("-----------------------------")
        print("Vehicle :", class_name)
        print("Confidence :", confidence)
        print("Coordinates :", x1, y1, x2, y2)

        # Get frame size
        height, width = frame.shape[:2]

        # Choose the line position (middle of the frame)
        line_y = height // 2

        # Draw a horizontal green line
        cv2.line(
            frame,
            (0, line_y),
            (width, line_y),
            (0, 255, 0),
            2
)

    # Show the frame
    cv2.imshow("YOLO Detection", frame)

    # Wait 1 millisecond
    key = cv2.waitKey(1)

    # Exit when Q is pressed
    if key == ord("q"):
        break

# Release the video
cap.release()

# Close all OpenCV windows
cv2.destroyAllWindows()