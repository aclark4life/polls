from datetime import timedelta

from django.db import models
from django.utils import timezone
from django_mongodb_backend.fields import ArrayField, EmbeddedModelArrayField
from django_mongodb_backend.indexes import SearchIndex
from django_mongodb_backend.managers import MongoManager
from django_mongodb_backend.models import EmbeddedModel


class Choice(EmbeddedModel):
    choice_text = models.CharField(max_length=200)
    votes = models.IntegerField(default=0)

    def __str__(self):
        return self.choice_text


class Question(models.Model):
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField("date published")
    choices = EmbeddedModelArrayField(Choice, blank=True, default=list)
    tags = ArrayField(models.CharField(max_length=50), blank=True, default=list)

    objects = MongoManager()

    class Meta:
        indexes = [
            SearchIndex(
                name="polls_question_search",
                field_mappings={
                    "question_text": {"type": "string"},
                    "tags": {"type": "string"},
                },
            ),
        ]

    def __str__(self):
        return self.question_text

    def was_published_recently(self):
        return self.pub_date >= timezone.now() - timedelta(days=1)

    def total_votes(self):
        return sum(c.votes for c in self.choices)
