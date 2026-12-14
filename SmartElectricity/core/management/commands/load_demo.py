from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta
from random import uniform
from core.models import Profile, Meter, Reading

class Command(BaseCommand):
    help = "Create demo consumer, meter and sample readings."
    def handle(self,*args,**kwargs):
        user,_=User.objects.get_or_create(username="demo_consumer",defaults={"email":"demo@example.com"})
        user.set_password("Demo@12345"); user.save()
        Profile.objects.get_or_create(user=user,defaults={"role":"consumer","phone":"9000000000"})
        meter,_=Meter.objects.get_or_create(meter_number="VW-DEMO-001",defaults={"owner":user,"location":"Demo Home, Guntur","tariff_per_unit":6.5})
        today=timezone.localdate()
        for n in range(14,0,-1):
            day=today-timedelta(days=n)
            Reading.objects.get_or_create(meter=meter,reading_date=day,defaults={"units":round(uniform(4,9),2),"previous_units":round(uniform(4,9),2),"source":"demo"})
        self.stdout.write(self.style.SUCCESS("Demo account ready: demo_consumer / Demo@12345"))
