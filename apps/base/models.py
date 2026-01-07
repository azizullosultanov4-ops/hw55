from django.db import models

# Create your models here.
class Restaurant(models.Model):
    title  = models.CharField(max_length=200, verbose_name="Название сайта")
    description = models.CharField(max_length=200,verbose_name="Описание")
    email = models.EmailField(verbose_name="Email")
    phone = models.CharField(max_length=100, verbose_name="Номер телефона ")
    locate = models.CharField(max_length=100, verbose_name="Адрес сайта ")
    logo = models.ImageField(upload_to='logos/',verbose_name="Логотип сайта ") 
