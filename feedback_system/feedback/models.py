from django.db import models
from django.contrib.auth.models import User

class Feedback(models.Model):
    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='student_feedback'
    )

    teacher = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='teacher_feedback'
    )

    teaching = models.IntegerField()
    communication = models.IntegerField()
    punctuality = models.IntegerField()

    comment = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.student} -> {self.teacher}'