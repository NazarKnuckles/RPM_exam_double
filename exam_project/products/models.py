from django.db import models
from django.core.exceptions import ValidationError

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=150, verbose_name='Название')
    category = models.CharField(max_length=100, verbose_name='Категория')
    price = models.DecimalField(max_digits=10, decimal_places = 10, verbose_name='Цена')
    sku = models.CharField(max_length=50, unique=True, verbose_name='Артикул')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    
    def __str__(self):
        return self.name
    
    def clean(self):
        if not self.name or not self.name.rstrip():
            raise ValidationError({'name':'Имя не должно быть пустым'})
    
        if self.price:
            if self.price <= 0:
                raise ValidationError({'price': 'Цена не должна быть отрицательной или нулевой'})
            if '.' in str(self.price) and str(self.price)[-3] != '.' and str(self.price)[-2] != '.':
                raise ValidationError({'price': 'Цена должна содержать не более 2 знаков после запятой и не должна заканчиваться запятой'})
        else:
            raise ValidationError({'price': 'Цена должна быть указано'})
        
        if Product.objects.filter(sku=self.sku).exclude(pk=self.pk).exists():
            raise ValidationError({'sku': 'Товар с таким артикулом уже существует.'})
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
