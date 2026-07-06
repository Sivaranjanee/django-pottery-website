from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Register
from .models import Subscriber

# Create your views here.
def index(request):
    return render(request,'index.html')

def register(request):
    if request.method == "POST":
        print(request.POST)
        print("NAME:", request.POST.get('name'))
        print("MOBILE:", request.POST.get('mobile'))
        print("EMAIL:", request.POST.get('email'))
        print("PASSWORD:", request.POST.get('password'))
        
        Register.objects.create(
            name=request.POST.get('name'),
            mobile=request.POST.get('mobile'),
            email=request.POST.get('email'),
            password=request.POST.get('password')
        )
        return render(request, 'register.html',
                      {'message': 'Application submitted successfully!'})
    return render(request, 'register.html')

def old_url_redirect(request):
    return redirect("new_url")

def new_url_view(request):
    return HttpResponse("This is the new url")

def pro(request):
    return render(request, 'products.html')

def subscribe(request):
    print("Subscribe view called")
    email = request.POST.get("email")
    print("Email =", email)

    if email:
        Subscriber.objects.get_or_create(email=email)

    return render (request, "index.html", {
        "msg": "you are subscribed successfully!"
    })

def events(request):
    return render(request, "event_registration.html")