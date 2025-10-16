from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

# TODO: Puedes reemplazar esta data estática por una fuente real (DB) si quieres.
SAMPLE_DATA = [
    {"year": 2015, "emissions": 5.2, "emission_type": "CO2", "country": "United Kingdom", "activity": "Air travel"},
    {"year": 2016, "emissions": 2.9, "emission_type": "N2O", "country": "United Kingdom", "activity": "Waste"},
    {"year": 2017, "emissions": 5.0, "emission_type": "CO2", "country": "United Kingdom", "activity": "Air travel"},
    {"year": 2018, "emissions": 3.1, "emission_type": "N2O", "country": "United Kingdom", "activity": "Waste"},
    {"year": 2019, "emissions": 5.7, "emission_type": "CO2", "country": "United Kingdom", "activity": "Air travel"},
]

class EmissionsListView(APIView):
    def get(self, request):
        return Response(SAMPLE_DATA, status=status.HTTP_200_OK)