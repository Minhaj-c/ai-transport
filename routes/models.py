from django.db import models

class Route(models.Model):
    route_number = models.CharField(max_length=10,unique=True)
    start_point = models.CharField(max_length=100)
    end_point = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.route_number} - {self.start_point} --> {self.end_point}"


class Stop(models.Model):
    route = models.ForeignKey(Route,on_delete=models.CASCADE ,related_name="stops")
    stop_name = models.CharField(max_length=100)
    stop_order = models.PositiveIntegerField()
    
    def __str__(self):
        return f"{self.stop_name} ({self.route.route_number})"    
