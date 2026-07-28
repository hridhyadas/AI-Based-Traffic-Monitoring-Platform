import cv2
from ultralytics import YOLO
from utils import live_data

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

    # Store IDs of vehicles already counted
    counted_ids = set()

    # Total vehicle count
    vehicle_count = 0

    while True:

        success, frame = cap.read()

        if not success:
            print("Video finished.")
            break

        # Frame size
        height, width = frame.shape[:2]

        # Counting line (middle of frame)
        line_y = height // 2

        # Run tracking
        results = model.track(
            frame,
            persist=True
        )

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

            # Tracking ID
            track_id = -1

            if box.id is not None:
                track_id = int(box.id[0])

            # Bounding box
            x1, y1, x2, y2 = map(int, box.xyxy[0])

            # Center of vehicle
            center_x = (x1 + x2) // 2
            center_y = (y1 + y2) // 2

            # --------------------------
            # Vehicle Counting Logic
            # --------------------------
            if center_y > line_y and track_id not in counted_ids:
                counted_ids.add(track_id)
                vehicle_count += 1

                # Update shared live data
                live_data.vehicle_count = vehicle_count

                print(f"Vehicle Count : {vehicle_count}")

            # Label
            label = f"ID:{track_id} {class_name}"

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

            # Draw center point
            cv2.circle(
                frame,
                (center_x, center_y),
                5,
                (0, 0, 255),
                -1
            )

        # Draw counting line
        cv2.line(
            frame,
            (0, line_y),
            (width, line_y),
            (0, 255, 0),
            2
        )

        # Update shared live data
        live_data.vehicle_count = vehicle_count
        
        # Display total count
        cv2.putText(
            frame,
            f"Vehicle Count : {vehicle_count}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 0, 0),
            2
        )

        # Show frame
        cv2.imshow("Vehicle Counter", frame)

        # Press Q to quit
        key = cv2.waitKey(1)

        if key == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()