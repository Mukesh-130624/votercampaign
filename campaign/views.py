from django.http import JsonResponse
from openpyxl import Workbook, load_workbook
import os, json
from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
def save_to_excel(request):
    if request.method == "POST":
        data = json.loads(request.body)
        file_path = "voter_data.xlsx"

        # Load or create workbook
        if os.path.exists(file_path):
            wb = load_workbook(file_path)
            ws = wb.active
        else:
            wb = Workbook()
            ws = wb.active
            ws.append(
                ["Name", "Mobile", "Email", "Registered Mobile", "Payment Status"]
            )

        ws.append(
            [
                data.get("name"),
                data.get("mobile"),
                data.get("email"),
                data.get("registeredMobile"),
                data.get("paymentStatus"),
            ]
        )

        wb.save(file_path)
        return JsonResponse({"message": "✅ Data saved to Excel successfully"})
    return JsonResponse({"error": "Invalid request"}, status=400)
