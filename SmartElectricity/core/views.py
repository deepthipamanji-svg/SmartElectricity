from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Sum, Count
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .forms import RegisterForm, ReadingForm, MeterForm
from .models import Profile, Meter, Reading, Alert
from .detection import analyze_reading

def is_staff_role(user):
    return user.is_authenticated and (user.is_staff or getattr(getattr(user,"profile",None),"role","") in ("admin","officer"))

def home(request):
    if request.user.is_authenticated: return redirect("dashboard")
    return render(request,"core/home.html")

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user, phone=form.cleaned_data.get("phone",""))
            login(request,user)
            messages.success(request,"Account created successfully.")
            return redirect("dashboard")
    else: form = RegisterForm()
    return render(request,"core/form_page.html",{"form":form,"heading":"Create consumer account"})

def login_view(request):
    from django.contrib.auth import authenticate
    from django.contrib.auth.forms import AuthenticationForm
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request,form.get_user())
            return redirect("dashboard")
    else: form = AuthenticationForm(request)
    return render(request,"core/form_page.html",{"form":form,"heading":"Sign in"})

def logout_view(request):
    logout(request); return redirect("home")

@login_required
def dashboard(request):
    meters = Meter.objects.all() if is_staff_role(request.user) else Meter.objects.filter(owner=request.user)
    meter_ids = meters.values_list("id",flat=True)
    rs = Reading.objects.filter(meter_id__in=meter_ids)
    al = Alert.objects.filter(meter_id__in=meter_ids)
    context = {
        "meters":meters,"meter_count":meters.count(),
        "total_units":rs.aggregate(v=Sum("units"))["v"] or 0,
        "alert_count":al.filter(status="pending").count(),
        "recent_readings":rs.select_related("meter")[:8],
        "recent_alerts":al.select_related("meter","reading")[:5],
    }
    return render(request,"core/dashboard.html",context)

@login_required
def readings(request):
    qs = Reading.objects.select_related("meter","meter__owner")
    if not is_staff_role(request.user): qs = qs.filter(meter__owner=request.user)
    return render(request,"core/readings.html",{"readings":qs[:200],"can_manage":is_staff_role(request.user)})

@login_required
def add_reading(request):
    form = ReadingForm(request.POST or None)
    if not is_staff_role(request.user):
        form.fields["meter"].queryset = Meter.objects.filter(owner=request.user)
    if request.method == "POST" and form.is_valid():
        reading = form.save()
        result = analyze_reading(reading)
        if result:
            Alert.objects.create(meter=reading.meter,reading=reading,score=result["score"],reason=result["reason"])
            messages.warning(request,"Unusual pattern flagged for review. This is not proof of theft.")
        else: messages.success(request,"Reading saved. No anomaly rule was triggered.")
        return redirect("readings")
    return render(request,"core/form_page.html",{"form":form,"heading":"Add electricity reading"})

@login_required
def alerts(request):
    qs = Alert.objects.select_related("meter","reading","reviewed_by")
    if not is_staff_role(request.user): qs = qs.filter(meter__owner=request.user)
    return render(request,"core/alerts.html",{"alerts":qs,"can_review":is_staff_role(request.user)})

@login_required
def review_alert(request,pk):
    if not is_staff_role(request.user): return redirect("alerts")
    alert = get_object_or_404(Alert,pk=pk)
    if request.method == "POST":
        status = request.POST.get("status")
        if status in dict(Alert.STATUS):
            alert.status=status; alert.reviewed_by=request.user; alert.save()
            messages.success(request,"Alert review status updated.")
    return redirect("alerts")

@login_required
def consumers(request):
    if not is_staff_role(request.user): return redirect("dashboard")
    return render(request,"core/consumers.html",{"consumers":User.objects.filter(meters__isnull=False).distinct().prefetch_related("meters")})

@login_required
def add_meter(request):
    if not is_staff_role(request.user): return redirect("dashboard")
    form=MeterForm(request.POST or None)
    if request.method=="POST" and form.is_valid():
        form.save(); messages.success(request,"Meter created."); return redirect("consumers")
    return render(request,"core/form_page.html",{"form":form,"heading":"Add electricity meter"})

@login_required
def billing(request):
    qs=Reading.objects.select_related("meter")
    if not is_staff_role(request.user): qs=qs.filter(meter__owner=request.user)
    return render(request,"core/billing.html",{"readings":qs[:200]})
