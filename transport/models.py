from django.db import models

# Create your models here.
class Bus(models.Model):
    number_plate=models.CharField(max_length=20,unique=True)
    capacity=models.IntegerField()
    mileage=models.FloatField(help_text="Mileage in kilometer per litre")
    active=models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.number_plate} (Capacity : {self.capacity})"
    
    
class Route(models.Model):
    name=models.CharField(max_length=100,unique=True)
    start_point=models.CharField( max_length=100)
    end_point=models.CharField(max_length=100)
    distance=models.FloatField()
    
    def __str__(self):
        return f"{self.name} : {self.start_point} --> {self.end_point} "
    
class fuelLog(models.Model):
    bus=models.ForeignKey(Bus,on_delete=models.CASCADE)
    date=models.DateField(auto_now_add=True)
    fuel_liters=models.FloatField()
    kilometers_driven=models.FloatField()
    
    def fuelEfficency(self):
        if self.fuel_liters>0:
            return self.kilometers_driven/self.fuel_liters
        return 0
    def __str__(self):
        return f"Fuel log for {self.bus.number_plate} on {self.date}"
    
        