from django.http import HttpResponse, JsonResponse

def home(request):
	ctx = {}
	return JsonResponse({"status": True})