import pandas as pd
import io
from django.http import FileResponse
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from .models import Equipment
from .serializers import EquipmentSerializer
from rest_framework.permissions import IsAuthenticated

class EquipmentProcessView(APIView):
    permission_classes = [IsAuthenticated]
    parser_classes = (MultiPartParser, FormParser)

    def post(self, request, *args, **kwargs):
        file_obj = request.FILES.get('file')
        if not file_obj:
            return Response({"error": "No file uploaded"}, status=400)

        df = pd.read_csv(file_obj)

        summary = {
            "total_count": len(df),
            "avg_flowrate": df['Flowrate'].mean(),
            "avg_pressure": df['Pressure'].mean(),
            "avg_temp": df['Temperature'].mean(),
            "type_distribution": df['Type'].value_counts().to_dict()
        }

        for _, row in df.iterrows():
            Equipment.objects.create(
                name=row['Equipment Name'],
                equipment_type=row['Type'],
                flowrate=row['Flowrate'],
                pressure=row['Pressure'],
                temperature=row['Temperature']
            )

        history = Equipment.objects.all().order_by('-uploaded_at')[:5]
        history_serializer = EquipmentSerializer(history, many=True)

        return Response({
            "summary": summary,
            "history": history_serializer.data
        })
    
def export_equipment_pdf(request):
    buffer = io.BytesIO()

    doc = SimpleDocTemplate(buffer, pagesize=letter)
    elements = []

    # 1. data from the database
    data = Equipment.objects.all().order_by('-uploaded_at')[:15]
    
    # 2. table Data
    table_data = [['Name', 'Type', 'Flowrate', 'Pressure', 'Temp']]
    for item in data:
        table_data.append([
            item.name, 
            item.equipment_type, 
            str(item.flowrate), 
            str(item.pressure), 
            str(item.temperature)
        ])

    # 3. table and Style
    t = Table(table_data)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
    ]))

    elements.append(t)
    
    # PDF
    doc.build(elements)

    buffer.seek(0)
    return FileResponse(buffer, as_attachment=True, filename='equipment_report.pdf')