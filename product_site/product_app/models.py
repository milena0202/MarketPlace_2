from django.db import models

class Category(models.Model):
    category_image = models.ImageField(upload_to='category_image/')
    category_name = models.CharField(max_length=120)

    def __str__(self):
        return f'{self.category_name}'

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=120)
    price = models.IntegerField()
    article_number = models.IntegerField(unique=True)
    is_official = models.BooleanField(default=False)
    video = models.FileField(upload_to='product_video/')
    description = models.TextField()
    created_date = models.DateField(auto_now_add=True)
    owner = models.IntegerField()

    def __str__(self):
        return f'{self.product_name}'

class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    product_image = models.ImageField(upload_to='product_image/')

    def __str__(self):
        return f'{self.product_image}'