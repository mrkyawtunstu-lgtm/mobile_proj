from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class CategoryModels(models.Model):
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='image',null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class PostModels(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.IntegerField(default=0)
    main_image = models.ImageField(upload_to='image',blank=True,null=True)
    image2 = models.ImageField(upload_to='image',blank=True,null=True)
    image3 = models.ImageField(upload_to='image',blank=True,null=True)
    image4 = models.ImageField(upload_to='image',blank=True,null=True)
    image5 = models.ImageField(upload_to='image',blank=True,null=True)
    category = models.ForeignKey(CategoryModels,on_delete=models.CASCADE,null=True,blank=True)
    status = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    
class Cart(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)

    def __str__(self):
        return self.user.username
    

class CartItem(models.Model):
    cart = models.ForeignKey(Cart,on_delete=models.CASCADE,related_name='items')
    product = models.ForeignKey(PostModels,on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def get_total(self):
        return self.product.price * self.quantity
    


class OTPModel(models.Model):
    code = models.CharField(max_length=6)
    email = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True,null=True)