from django.db import models

# Create your models here.
class Article(models.Model):
    name=models.CharField(max_length=50)
    description=models.TextField()
    image= models.ImageField(upload_to="images", blank=True)
    price=models.DecimalField(max_digits=50, decimal_places=2)
    actif=models.BooleanField(default=True)

    class Meta:
        verbose_name =('Article')
        verbose_name_plural=('Articles')
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse("update", kwargs={"my_id": self.pk})