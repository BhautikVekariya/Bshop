from django.db import models

# Create your models here.

# Every model which inherits from models.Model, (Model class from the models module from django.db)
# will create a table by name <app_name>_<model_calss_name> in the db.
# fro eg, here product class will get a table called mainapp_product in the db.
# After creating, altering or removing any class definition or object variable here,
# we need to run two commands.
# 1. To generate the migration Scripts - 'python manage.py makemigrations <app_name>'
# 2. To run the migration scripts -'python manage.py migrate'
# This generates adn runs the necessary sql ddl statements automatically depending on the db config

class Product(models.Model):
    title= models.CharField(max_length=200) # This becomes VARCHAR(200)
    price = models.PositiveIntegerField()  # This becomes INT with check value >=0
    desc = models.TextField(max_length=500, null=True)
    image = models.ImageField(upload_to='products/', null=True)

    def __str__(self):
      return f"Proudct : {self.title} for Rs. {self.price}."