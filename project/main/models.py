from django.db import models



class Companiya(models.Model):
    name=models.CharField(max_length=150,unique=True)
    text = models.TextField(blank=True, null=True)
    views = models.IntegerField(default=0)


    def __str__(self):
        return f"{self.name}"

    def __repr__(self):
        return f"PK:{self.pk}. {self.name}"


class Bino(models.Model):
    name=models.CharField(max_length=255)
    text=models.TextField(blank=True,null=True)
    created_bino=models.DateTimeField(auto_now_add=True)
    updated_bino=models.DateTimeField(auto_now=True)
    companiya=models.ForeignKey(Companiya,on_delete=models.CASCADE)
    views=models.IntegerField(default=0)
    image=models.ImageField(upload_to="images/",null=True,blank=True)

    def __str__(self):
        return self.name
