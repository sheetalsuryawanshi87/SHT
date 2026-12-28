from django.http import HttpResponse
def hello(request):
    return HttpResponse("Hello, Smart Household Tracker!")