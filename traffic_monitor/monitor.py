import cv2
from ultralytics import YOLO
from traffic_monitor.save_data import create_csv, save_data
from utils import live_data

def main():

    # Create CSV file
    create_csv()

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
    cap = cv2.VideoCapture(
        "datasets/traffic_videos/sample.mp4"
    )

    if not cap.isOpened():
        print("Error: Cannot open video.")
        return

    # Read first frame to get size
    success, frame = cap.read()

    if not success:
        print("Error: Cannot read video.")
        return

    height, width = frame.shape[:2]

    # Create output video
    fps = cap.get(cv2.CAP_PROP_FPS)

    print("FPS:", fps)
    fourcc = cv2.VideoWriter_fourcc(*"XVID")

    out = cv2.VideoWriter(
        "outputs/processed_video/traffic_output.avi",
        fourcc,
        fps,
        (width, height)
)
    print("VideoWriter opened:", out.isOpened())
    print("Width:", width, "Height:", height)

    # Restart video
    cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

    # Store counted IDs
    counted_ids = set()

    # Total vehicle count
    vehicle_count = 0

    # Frame counter
    frame_count = 0

    while True:

        success, frame = cap.read()

        if not success:
            print("Video finished.")
            break

        frame_count += 1

        # Density
        vehicle_density = 0

        # Vehicle type counters
        car_count = 0
        bike_count = 0
        truck_count = 0
        bus_count = 0

        height, width = frame.shape[:2]
        line_y = height // 2

        # Tracking
        results = model.track(
            frame,
            persist=True
        )

        for box in results[0].boxes:

            class_id = int(box.cls[0])
            confidence = float(box.conf[0])

            if confidence < 0.5:
                continue

            class_name = model.names[class_id]

            if class_name not in VEHICLE_CLASSES:
                continue

            vehicle_density += 1

            # Count vehicle types
            if class_name == "car":
                car_count += 1
            elif class_name == "motorcycle":
                bike_count += 1
            elif class_name == "truck":
                truck_count += 1
            elif class_name == "bus":
                bus_count += 1

            # Tracking ID
            track_id = -1

            if box.id is not None:
                track_id = int(box.id[0])

            # Bounding box
            x1, y1, x2, y2 = map(
                int,
                box.xyxy[0]
            )

            # Center point
            center_x = (x1 + x2) // 2
            center_y = (y1 + y2) // 2

            # Vehicle counting
            if (
                center_y > line_y
                and track_id not in counted_ids
            ):
                counted_ids.add(track_id)
                vehicle_count += 1

            # Get color based on vehicle class
            color = CLASS_COLORS.get(class_name, (0, 255, 0))

            # Draw bounding box
            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                color,
                2
            )

            # Label text format: "car ID: 28" or "car"
            label = f"{class_name} ID: {track_id}" if track_id != -1 else f"{class_name}"

            # Calculate label text size
            (text_w, text_h), _ = cv2.getTextSize(
                label,
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                2
            )

            # Draw filled header badge for label
            bg_y1 = max(0, y1 - text_h - 8)
            bg_y2 = y1
            cv2.rectangle(
                frame,
                (x1, bg_y1),
                (x1 + text_w + 8, bg_y2),
                color,
                -1
            )

            # Draw label text inside header badge
            cv2.putText(
                frame,
                label,
                (x1 + 4, max(text_h + 2, bg_y2 - 4)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (255, 255, 255),
                2
            )

            # Center point
            cv2.circle(
                frame,
                (center_x, center_y),
                5,
                (0, 0, 255),
                -1
            )

        # Congestion
        if vehicle_density < 5:
            congestion = "LOW"

        elif vehicle_density < 10:
            congestion = "MEDIUM"

        else:
            congestion = "HIGH"

        # Update live dashboard data
        live_data.vehicle_count = vehicle_count
        live_data.vehicle_density = vehicle_density
        live_data.congestion = congestion

        live_data.cars = car_count
        live_data.bikes = bike_count
        live_data.trucks = truck_count
        live_data.buses = bus_count

        # Save data every 30 frames
        if frame_count % 30 == 0:

            save_data(
                vehicle_count,
                vehicle_density,
                congestion,
                car_count,
                bike_count,
                truck_count,
                bus_count
            )

        # Counting line
        cv2.line(
            frame,
            (0, line_y),
            (width, line_y),
            (0, 255, 0),
            2
        )

        # Vehicle Count
        cv2.putText(
            frame,
            f"Vehicle Count : {vehicle_count}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 0, 0),
            2
        )

        # Density
        cv2.putText(
            frame,
            f"Density : {vehicle_density}",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 255, 0),
            2
        )

        # Congestion
        cv2.putText(
            frame,
            f"Traffic : {congestion}",
            (20, 120),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            2
        )

        # Save frame to output video
        if frame_count % 2 == 0:
            print("Writing frame:", frame_count)

        out.write(frame)

        # Show frame
        cv2.imshow(
            "AI Traffic Monitoring Platform",
            frame
        )

        if cv2.waitKey(1) == ord("q"):
            break

    cap.release()
    out.release()
    cv2.destroyAllWindows()

    # Convert AVI to MP4 for browser compatibility
    try:
        import subprocess
        import shutil
        import imageio_ffmpeg   
        ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()
        print("Converting output video to browser-compatible MP4 format...")
        out_mp4 = "outputs/processed_video/traffic_output.mp4"
        static_mp4 = "web_dashboard/static/videos/traffic_output.mp4"
        subprocess.run([
            ffmpeg_path,
            "-y",
            "-i", "outputs/processed_video/traffic_output.avi",
            "-c:v", "libx264",
            "-pix_fmt", "yuv420p",
            out_mp4
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        os.makedirs(os.path.dirname(static_mp4), exist_ok=True)
        shutil.copyfile(out_mp4, static_mp4)
        print("Video successfully converted and updated in dashboard static folder.")
    except Exception as e:
        print(f"Error converting video to MP4: {e}")


if __name__ == "__main__":
    main()