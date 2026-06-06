import io, base64
from PIL import Image
from django.core.files.base import ContentFile
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from .serializers import ReportSerializer
from .models import Report
from .yolo_detector import detect_image

class UploadReportView(APIView):
    permission_classes = [permissions.AllowAny]

    def safe_float(self, value):
        """Convert string to float safely."""
        if value is None:
            return None
        value = str(value).strip()

        if value in ["", "null", "None", "undefined"]:
            return None

        try:
            return float(value)
        except:
            return None

    def post(self, request, format=None):
        img_file = request.FILES.get('image')
        img_b64 = request.data.get('image_base64')

        # ---- FIXED GPS PARSING ----
        lat = self.safe_float(request.data.get("latitude"))
        lon = self.safe_float(request.data.get("longitude"))

        # IMAGE PROCESSING
        if img_file:
            pil_img = Image.open(img_file).convert('RGB')

        elif img_b64:
            try:
                header, data = img_b64.split(',', 1) if "," in img_b64 else (None, img_b64)
                image_data = base64.b64decode(data)
                pil_img = Image.open(io.BytesIO(image_data)).convert('RGB')
            except:
                return Response({"detail": "Invalid base64 image"}, status=400)
        else:
            return Response({"detail": "No image provided"}, status=400)

        # YOLO
        result = detect_image(pil_img, conf_thres=0.25)
        status_label = result.get("status", "unknown")
        conf = result.get("confidence") or 0.0

        img_buf = io.BytesIO()
        pil_img.save(img_buf, format="JPEG")
        django_file = ContentFile(img_buf.getvalue(), name="upload.jpg")

        # ---- SAVE REPORT ----
        report = Report.objects.create(
            image=django_file,
            latitude=lat,
            longitude=lon,
            status=status_label,
            confidence=conf,
        )

        serializer = ReportSerializer(report)

        return Response({
            "report": serializer.data,
            "detection": {"status": status_label, "confidence": conf}
        })


from rest_framework.decorators import api_view
from django.db.models import F
import math

def haversine(lat1, lon1, lat2, lon2):
    R = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1))*math.cos(math.radians(lat2))*math.sin(dlon/2)**2
    c = 2*math.atan2(math.sqrt(a), math.sqrt(1-a))
    return R * c

@api_view(['GET'])
def nearby_reports(request):
    lat = request.GET.get('lat')
    lon = request.GET.get('lon')
    radius_km = float(request.GET.get('radius_km', '1'))
    if not lat or not lon:
        return Response({'detail': 'lat and lon required'}, status=400)
    lat = float(lat); lon = float(lon)
    reports = Report.objects.exclude(latitude__isnull=True).exclude(longitude__isnull=True)[:500]
    nearby = []
    for r in reports:
        d = haversine(lat, lon, r.latitude, r.longitude)
        if d <= radius_km:
            nearby.append({'id': r.id, 'latitude': r.latitude, 'longitude': r.longitude, 'status': r.status, 'confidence': r.confidence, 'distance_km': d})
    return Response({'count': len(nearby), 'results': nearby})

@api_view(['GET'])

def list_reports(request):

    reports = Report.objects.all().order_by('-id')  # newest first

    serializer = ReportSerializer(reports, many=True)

    return Response(serializer.data)
