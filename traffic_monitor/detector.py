import cv2
from ultralytics import YOLO


def main():

    # Load YOLO model
    model = YOLO("models/yolov8n.pt")

    # Vehicle classes
    VEHICLE_CLASSES = [
        "car",
        "bus",
        "truck",
        "motorcycle",
        "bicycle"
    ]

    # Color mapping for each vehicle class (BGR format)
    CLASS_COLORS = {
        "car": (0, 200, 0),          # Bright Green
        "bus": (0, 140, 255),        # Orange
        "truck": (0, 215, 255),       # Yellow
        "motorcycle": (200, 60, 140),  # Purple
        "bicycle": (230, 216, 0)      # Cyan
    }

    # Open video 
    cap = cv2.VideoCapture("datasets/traffic_videos/sample.mp4")

    if not cap.isOpened():
        print("Error: Cannot open video.")
        return

    while True:

        # Reads frame by frame
        success, frame = cap.read()

        # Check if the video is finished
        if not success:
            print("Video finished.")
            break

        # Get frame dimensions
        height, width = frame.shape[:2]

        # Calculate the middle of the frame
        line_y = height // 2

        # Detect objects
        results = model(frame)

        # Loop through detected objects
        for box in results[0].boxes:

            # Get class ID
            class_id = int(box.cls[0])

            # Get confidence
            confidence = float(box.conf[0])

            # Filter out detections with low confidence
            if confidence < 0.5:
                continue

            # Get class name
            class_name = model.names[class_id]

            # Filter out non-vehicle classes
            if class_name not in VEHICLE_CLASSES:
                continue

            color = CLASS_COLORS.get(class_name, (0, 255, 0))

            # Get bounding box coordinates
            x1, y1, x2, y2 = map(int, box.xyxy[0])

            # Create label
            label = f"{class_name} {confidence:.2f}"

            # Draw bounding box
            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                color,
                2
            )

            # Draw label header badge
            (text_w, text_h), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 2)
            bg_y1 = max(0, y1 - text_h - 8)
            bg_y2 = y1
            cv2.rectangle(frame, (x1, bg_y1), (x1 + text_w + 8, bg_y2), color, -1)

            # Draw label text
            cv2.putText(
                frame,
                label,
                (x1 + 4, max(text_h + 2, bg_y2 - 4)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (255, 255, 255),
                2
            )

        # Draw vertical line
        cv2.line(
            frame,
            (0, line_y),
            (width, line_y),
            (0, 255, 0),
            2
        )

        # Display the frame
        cv2.imshow("YOLO Detection", frame)

        # Wait for key press
        key = cv2.waitKey(1)

        # Exit on 'q' key press
        if key == ord("q"):
            break

    # Release the video capture
    cap.release()

    # Close all windows
    cv2.destroyAllWindows()


# Run the main function
if __name__ == "__main__":
    main()