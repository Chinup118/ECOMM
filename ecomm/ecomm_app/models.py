from django.db import models

# Create your models here.
class Product(models.Model):
    CAT=((1, 'Mobile'),(2, 'Shoes'),(3, 'Clothes'))
    name=models.CharField(max_length=50, verbose_name='Product Name')
    price=models.FloatField()
    pdetails=models.CharField(max_length=100, verbose_name='Product Details')
    cat=models.IntegerField(verbose_name='Category', choices=CAT)
    is_active=models.BooleanField(default=True, verbose_name='Available')
    pimage=models.ImageField(upload_to='image')

    def __str__(self):
        return self.name