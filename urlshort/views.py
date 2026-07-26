from django.shortcuts import render,redirect
from django.core.validators import URLValidator
from django.core.exceptions import ValidationError
from django.contrib import messages

from django.http import HttpResponse
from .models import ShortURL
from django.shortcuts import get_object_or_404
import random
import string

# Create your views here.

def codeGenerate():
    chars = string.ascii_letters + string.digits
    return "".join(random.choices(chars,k=6))


def home(request):
    if request.method == "POST":
        original_url = request.POST["txtURL"]
        validator=URLValidator()
        try:
            validator(original_url)
            obj = ShortURL.objects.filter(original_url=original_url).first()
            if obj:
                short_code = obj.short_url
            else:
                short_code = codeGenerate()
                while ShortURL.objects.filter(short_url=short_code).exists():
                    short_code = codeGenerate()

                ShortURL.objects.create(
                    original_url=original_url,
                    short_url=short_code
                )
            return redirect("result",short_code)
        except ValidationError:
            print("Invalid URL")
            messages.error(request,"Invalid URL")
            return redirect('home')



    return render(request, "index.html")

def result(request,code):
    print("in result")
    context={"short_code":code}
    return render(request,"result.html",context)

def direction(request,code):
    try:
        obj=get_object_or_404(ShortURL,short_url=code)
        return redirect(obj.original_url)
    except:
        return HttpResponse("This mapping does not exist")

def history(request):
    urls=ShortURL.objects.all()
    context={"urls":urls}
    return render(request,"history.html",context)
