from django.shortcuts import render, redirect
from .models import TBCars


def index(request):
    return render(request, "index.html", {
        "appType": "Django"
    })


def createcar(request):
    return render(request, "createcar.html", {
        "appType": "Django"
    })


def createcarsave(request):
    if request.method == "POST":
        car = TBCars(
            carname=request.POST.get("carName"),
            carbrand=request.POST.get("carBrand"),
            carmodel=request.POST.get("carModel"),
            carprice=request.POST.get("carPrice"),
        )
        car.save()

    return redirect("readcar")


def readcar(request):
    rows = TBCars.objects.all()

    return render(request, "readcar.html", {
        "rows": rows,
        "appType": "Django"
    })


def updatecar(request):
    return render(request, "updatecar.html", {
        "appType": "Django"
    })


def updatecarsave(request):
    if request.method == "POST":

        oldName = request.POST.get("oldName")

        try:
            car = TBCars.objects.get(carname=oldName)

            car.carname = request.POST.get("carName")
            car.carbrand = request.POST.get("carBrand")
            car.carmodel = request.POST.get("carModel")
            car.carprice = request.POST.get("carPrice")

            car.save()

        except TBCars.DoesNotExist:
            pass

    return redirect("readcar")


def deletecar(request):
    return render(request, "deletecar.html", {
        "appType": "Django"
    })


def deletecarsave(request):
    if request.method == "POST":

        name = request.POST.get("carName")

        TBCars.objects.filter(carname=name).delete()

    return redirect("readcar")


def searchcar(request):
    return render(request, "searchcar.html", {
        "rows": [],
        "appType": "Django"
    })


def searchcarsave(request):

    rows = []

    if request.method == "POST":

        name = request.POST.get("carName")

        rows = TBCars.objects.filter(carname__icontains=name)

    return render(request, "searchcar.html", {
        "rows": rows,
        "appType": "Django"
    })


def help(request):
    return render(request, "index.html", {
        "appType": "Django"
    })