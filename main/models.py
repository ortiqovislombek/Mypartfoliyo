from django.db import models

class My_info(models.Model):
    name=models.CharField(max_length=100)
    birth_data=models.DateField()
    adress=models.CharField(max_length=200)
    email=models.EmailField()
    phone=models.CharField(max_length=50)
    git_link=models.URLField(blank=True)
    linkedin=models.URLField(blank=True)
    telegram=models.URLField(blank=True)
    insta=models.URLField(blank=True)
    
    def __str__(self):
        return self.name
