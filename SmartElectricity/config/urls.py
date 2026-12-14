from django.contrib import admin
from django.urls import path
from core import views
urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("register/", views.register, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("readings/", views.readings, name="readings"),
    path("readings/add/", views.add_reading, name="add_reading"),
    path("alerts/", views.alerts, name="alerts"),
    path("alerts/<int:pk>/review/", views.review_alert, name="review_alert"),
    path("consumers/", views.consumers, name="consumers"),
    path("meters/add/", views.add_meter, name="add_meter"),
    path("billing/", views.billing, name="billing"),
]
