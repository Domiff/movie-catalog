from django.db import models


class Movie(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    creation_date = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ["-creation_date"]
        indexes = [
            models.Index(fields=["title"]),
        ]

    def __str__(self):
        return self.title
