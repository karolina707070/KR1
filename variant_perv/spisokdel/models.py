from django.db import models


class Status(models.Model):
    name = models.CharField(max_length=155)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Статус'

class Priority(models.Model):
    type = models.TextField()

    def __str__(self):
        return self.type

    class Meta:
        verbose_name = 'Приоритет'

class Tasks(models.Model):
    name = models.CharField(max_length=200)
    description = models.CharField(max_length=200)
    completed = models.ForeignKey(Status, on_delete=models.CASCADE)
    priority = models.ForeignKey(Priority, on_delete=models.CASCADE)
