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

    # Open video
    cap = cv2.VideoCapture("datasets/traffic_videos/sample.mp4")

    if not cap.isOpened():
        print("Error: Cannot open video.")
        return

    while True:

        success, frame = cap.read()

        if not success:
            print("Video finished.")
            break

        # Reset density for each frame
        vehicle_density = 0

        # Run YOLO detection
        results = model(frame)

        # Process detected objects
        for box in results[0].boxes:

            class_id = int(box.cls[0])
            confidence = float(box.conf[0])

            # Ignore weak detections
            if confidence < 0.5:
                continue

            class_name = model.names[class_id]

            # Ignore non-vehicle objects
            if class_name not in VEHICLE_CLASSES:
                continue

            # Increase density
            vehicle_density += 1

            # Bounding box coordinates
            x1, y1, x2, y2 = map(int, box.xyxy[0])

            # Label
            label = f"{class_name} {confidence:.2f}"

            # Draw bounding box
            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            # Draw label
            cv2.putText(
                frame,
                label,
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (0, 255, 0),
                2
            )

        # ----------------------------
        # Determine congestion level
        # ----------------------------
        if vehicle_density < 5:
            congestion = "LOW"

        elif vehicle_density < 10:
            congestion = "MEDIUM"

        else:
            congestion = "HIGH"

        # Display traffic density
        cv2.putText(
            frame,
            f"Density : {vehicle_density}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 0, 0),
            2
        )

        # Display congestion level
        cv2.putText(
            frame,
            f"Traffic : {congestion}",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            2
        )

        # Show frame
        cv2.imshow("Traffic Monitoring System", frame)

        # Press Q to quit
        key = cv2.waitKey(1)

        if key == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()