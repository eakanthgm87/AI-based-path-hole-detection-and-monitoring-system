from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Report
from .serializers import ReportSerializer

@api_view(["GET"])
def all_reports(request):
    reports = Report.objects.all().order_by("-id")
    serializer = ReportSerializer(reports, many=True)
    return Response({"results": serializer.data})
