
from ultralytics import YOLO

# Load the pretrained YOLO26 Nano model
model = YOLO("yolo26n.pt")

# Run object detection on an example image
results = model.predict(
    source="https://ultralytics.com/images/bus.jpg",
    device=0,
    conf=0.25
)

# Display the results

for result in results:

    print("Image dimensions (height, width):", result.orig_shape)

    for box in result.boxes:

        # Get the class
        class_id = int(box.cls[0].item())
        class_name = result.names[class_id]

        # Get the confidence score
        confidence = float(box.conf[0].item())

        # Get the bounding box coordinates
        x1, y1, x2, y2 = box.xyxy[0].cpu().tolist()

        print(f"Object: {class_name}")
        print(f"Confidence: {confidence:.2f}")
        print(f"Bounding box: ({x1:.0f}, {y1:.0f}, {x2:.0f}, {y2:.0f})")
        print("-------------------------")

    result.show()

