from django.urls import path
from .views import UploadReportView, nearby_reports,list_reports
from .api_views import all_reports

urlpatterns = [
    path('api/upload/', UploadReportView.as_view(), name='upload-report'),
    path('api/nearby/', nearby_reports, name='nearby-reports'),
    path("api/all/", all_reports),
    path('api/list/', list_reports),   # <-- NEW ENDPOINT

]



