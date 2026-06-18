from django.shortcuts import render, redirect, get_object_or_404
from .models import Parcel


# ---------------- DASHBOARD ----------------
def index(request):
    parcels = Parcel.objects.all()

    return render(request, "index.html", {
        "total": parcels.count(),
        "enregistre": parcels.filter(status=0).count(),
        "en_cours": parcels.filter(status=1).count(),
        "livre": parcels.filter(status=2).count(),
        "colis": parcels
    })


# ---------------- LISTE ----------------
def parcels(request):
    colis = Parcel.objects.all()
    return render(request, "parcels.html", {"colis": colis})


# ---------------- ADD ----------------
def add_parcel(request):
    if request.method == "POST":
        Parcel.objects.create(
            adress_dep=request.POST.get("adress_dep"),
            adress_arr=request.POST.get("adress_arr"),
            weight=request.POST.get("weight"),
            status=0
        )
        return redirect("parcels")

    return render(request, "add_parcel.html")


# ---------------- TRACKING ----------------
def tracking(request):
    parcel = None
    error = None

    if request.method == "POST":
        num = request.POST.get("tracking_number")
        try:
            parcel = Parcel.objects.get(tracking_number=num)
        except:
            error = "Colis introuvable"

    return render(request, "tracking.html", {
        "parcel": parcel,
        "error": error
    })


# ---------------- EDIT ----------------
def edit_parcel(request, pk):
    parcel = get_object_or_404(Parcel, id=pk)

    if request.method == "POST":
        parcel.weight = request.POST.get("weight")
        parcel.status = request.POST.get("status")
        parcel.save()
        return redirect("parcels")

    return render(request, "edit_parcel.html", {"parcel": parcel})


# ---------------- DELETE ----------------
def delete_parcel(request, pk):
    parcel = get_object_or_404(Parcel, id=pk)
    parcel.delete()
    return redirect("parcels")


# ---------------- ANALYTICS ----------------
def analytics(request):
    parcels = Parcel.objects.all()

    return render(request, "analytics.html", {
        "enregistre": parcels.filter(status=0).count(),
        "en_cours": parcels.filter(status=1).count(),
        "livre": parcels.filter(status=2).count(),
    })