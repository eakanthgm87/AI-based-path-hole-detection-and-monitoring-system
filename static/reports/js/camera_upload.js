const video = document.getElementById("video");
const captureButton = document.getElementById("captureBtn");

/* ----------------------------------------------------
   START CAMERA (Robust, Mobile Safe)
---------------------------------------------------- */
async function startCamera() {
  try {
    // iOS/Android required attributes
    video.setAttribute("playsinline", "true");
    video.setAttribute("muted", "true");
    video.muted = true;

    // Step 1: Get camera list
    const devices = await navigator.mediaDevices.enumerateDevices();
    let backCameraId = null;

    devices.forEach(d => {
      if (d.kind === "videoinput") {
        if (d.label.toLowerCase().includes("back") ||
            d.label.toLowerCase().includes("rear") ||
            d.label.toLowerCase().includes("environment")) {
          backCameraId = d.deviceId;
        }
      }
    });

    // Step 2: If back camera not found → fallback to last camera
    if (!backCameraId) {
      const cams = devices.filter(d => d.kind === "videoinput");
      backCameraId = cams[cams.length - 1]?.deviceId;
    }

    // Step 3: Start camera using exact deviceId
    const stream = await navigator.mediaDevices.getUserMedia({
      video: {
        deviceId: backCameraId ? { exact: backCameraId } : undefined,
        width: { ideal: 1280 },
        height: { ideal: 720 }
      },
      audio: false
    });

    video.srcObject = stream;

    await video.play().catch(err => {
      console.warn("Autoplay blocked:", err);
    });

    console.log("Camera started:", backCameraId);

  } catch (e) {
    console.error("Camera error:", e);
    alert("Camera permission blocked or camera not available.");
  }
}

/* ----------------------------------------------------
   SNAPSHOT (Stable)
---------------------------------------------------- */
function takeSnapshot() {
  if (!video.videoWidth) {
    alert("Camera not ready. Try again.");
    return null;
  }

  const canvas = document.createElement("canvas");
  canvas.width = video.videoWidth;
  canvas.height = video.videoHeight;

  const ctx = canvas.getContext("2d");
  ctx.drawImage(video, 0, 0, canvas.width, canvas.height);

  return canvas.toDataURL("image/jpeg", 0.85);
}

/* ----------------------------------------------------
   RELIABLE GPS FUNCTION
---------------------------------------------------- */
async function getDeviceLocation() {
  return new Promise((resolve) => {
    navigator.geolocation.getCurrentPosition(
      (pos) => {
        resolve({
          lat: pos.coords.latitude,
          lon: pos.coords.longitude
        });
      },
      (err) => {
        console.warn("GPS Error:", err.message);
        resolve({ lat: null, lon: null });
      },
      {
        enableHighAccuracy: true,
        timeout: 10000,
        maximumAge: 0
      }
    );
  });
}

/* ----------------------------------------------------
   UPLOAD IMAGE + GPS
---------------------------------------------------- */
async function uploadSnapshot() {
  const snapshot = takeSnapshot();
  if (!snapshot) return;

  const gps = await getDeviceLocation();

  const formData = new FormData();
  formData.append("image_base64", snapshot);

  if (gps.lat !== null) formData.append("latitude", gps.lat);
  if (gps.lon !== null) formData.append("longitude", gps.lon);

  console.log("Sending GPS:", gps);

  try {
    const resp = await fetch("/reports/api/upload/", {
      method: "POST",
      body: formData
    });

    const data = await resp.json();

    console.log("Upload Response:", data);

    if (window.mapMarkerCallback) {
      window.mapMarkerCallback(data);
    }
  } catch (e) {
    console.error("UPLOAD FAILED:", e);
    alert("Upload failed. Check console.");
  }
}

/* ----------------------------------------------------
   INIT
---------------------------------------------------- */
document.addEventListener("DOMContentLoaded", () => {
  startCamera();
  captureButton.addEventListener("click", uploadSnapshot);
});