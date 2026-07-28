import cv2

cap = cv2.VideoCapture("datasets/traffic_videos/sample.mp4")

ret, frame = cap.read()

height, width = frame.shape[:2]

fourcc = cv2.VideoWriter_fourcc(*"XVID")

out = cv2.VideoWriter(
    "test_output.avi",
    fourcc,
    20,
    (width, height)
)

count = 0

while True:
    ret, frame = cap.read()

    if not ret:
        break

    out.write(frame)
    count += 1

print("Frames written:", count)

cap.release()
out.release()

print("Finished")