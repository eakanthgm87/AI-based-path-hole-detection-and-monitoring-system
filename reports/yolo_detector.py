import os
import numpy as np
from ultralytics import YOLO
from django.conf import settings
from PIL import Image

# ---------------------------------------------------------
# LOAD YOLO MODEL
# ---------------------------------------------------------

MODEL_PATH = os.path.join(settings.BASE_DIR, "models", "pothole_model.pt")

print("Loading YOLO model from:", MODEL_PATH)

try:
    model = YOLO(MODEL_PATH)
    print("YOLO model loaded successfully!")
except Exception as e:
    print("ERROR loading YOLO model:", e)
    model = None


# ---------------------------------------------------------
# DETECTION FUNCTION (ERROR-PROOF)
# ---------------------------------------------------------

def detect_image(pil_image, conf_thres=0.3):
    """
    Run YOLO detection on a PIL image and return structured results.
    """

    if model is None:
        return {
            "status": "unknown",
            "confidence": 0.0,
            "boxes": []
        }

    # ---- Disable fuse safely (for models without BatchNorm) ----
    try:
        if hasattr(model, "model"):
            model.model.fuse = lambda *args, **kwargs: model.model
    except:
        pass

    # ---- Convert PIL → numpy ----
    img = np.array(pil_image)

    # ---- Run YOLO prediction (NO fuse argument!!) ----
    try:
        results = model.predict(
            source=img,
            conf=conf_thres,
            verbose=False
        )
    except Exception as e:
        print("YOLO inference error:", e)
        return {
            "status": "unknown",
            "confidence": 0.0,
            "boxes": []
        }

    if not results or len(results) == 0:
        return {
            "status": "unknown",
            "confidence": 0.0,
            "boxes": []
        }

    r = results[0]

    if not hasattr(r, "boxes") or len(r.boxes) == 0:
        return {
            "status": "unknown",
            "confidence": 0.0,
            "boxes": []
        }

    # Highest confidence detection
    best = max(r.boxes, key=lambda b: float(b.conf))

    cls_id = int(best.cls)
    conf = float(best.conf)
    label = model.names.get(cls_id, "unknown")

    xyxy = best.xyxy.tolist()

    return {
        "status": label,
        "confidence": conf,
        "boxes": [
            {
                "xyxy": xyxy,
                "cls": cls_id,
                "label": label,
                "conf": conf
            }
        ]
    }
