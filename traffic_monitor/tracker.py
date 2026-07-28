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

        height, width = frame.shape[:2]
        line_y = height // 2

        results = model.track(
            frame,
            persist=True
        )

        # Initialize vehicle counters for this frame
        car_count = 0
        bike_count = 0
        truck_count = 0
        bus_count = 0

        # Process detected objects
        for box in results[0].boxes:

            class_id = int(box.cls[0])
            confidence = float(box.conf[0])

            if confidence < 0.5:
                continue

            class_name = model.names[class_id]

            # Ignore non-vehicle objects
            if class_name not in VEHICLE_CLASSES:
                continue

            # Count vehicle types
            if class_name == "car":
                car_count += 1

            elif class_name == "motorcycle":
                bike_count += 1

            elif class_name == "truck":
                truck_count += 1

            elif class_name == "bus":
                bus_count += 1

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            label = f"ID:{track_id} {class_name}"

            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                label,
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (0, 255, 0),
                2
            )

        # Update shared live data
        live_data.cars = car_count
        live_data.bikes = bike_count
        live_data.trucks = truck_count
        live_data.buses = bus_count

        cv2.line(
            frame,
            (0, line_y),
            (width, line_y),
            (0, 255, 0),
            2
        )

        cv2.imshow("YOLO Detection", frame)

        key = cv2.waitKey(1)

        if key == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()