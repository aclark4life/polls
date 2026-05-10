from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from polls.models import Choice, Question


SAMPLES = [
    {
        "question_text": "What's your favorite Python web framework?",
        "tags": ["python", "web"],
        "choices": [
            ("Django", 0),
            ("Flask", 0),
            ("FastAPI", 0),
            ("Pyramid", 0),
        ],
    },
    {
        "question_text": "Which MongoDB feature do you use most?",
        "tags": ["mongodb", "database"],
        "choices": [
            ("Embedded documents", 0),
            ("Aggregation pipeline", 0),
            ("Atlas Search", 0),
        ],
    },
    {
        "question_text": "How do you prefer to deploy?",
        "tags": ["devops", "fun"],
        "choices": [
            ("Containers", 0),
            ("Serverless", 0),
            ("Bare metal", 0),
            ("It depends", 0),
        ],
    },
]


class Command(BaseCommand):
    help = "Seed the polls app with sample Questions and embedded Choices."

    def add_arguments(self, parser):
        parser.add_argument(
            "--reset",
            action="store_true",
            help="Delete all existing polls before seeding.",
        )

    def handle(self, *args, **opts):
        if opts["reset"]:
            deleted, _ = Question.objects.all().delete()
            self.stdout.write(self.style.WARNING(f"Deleted {deleted} existing question(s)."))
        now = timezone.now()
        for i, sample in enumerate(SAMPLES):
            q = Question(
                question_text=sample["question_text"],
                pub_date=now - timedelta(days=i * 365),
                tags=sample["tags"],
                choices=[Choice(choice_text=t, votes=v) for t, v in sample["choices"]],
            )
            q.save()
            self.stdout.write(self.style.SUCCESS(f"Created: {q.question_text} ({q.pk})"))
        self.stdout.write(self.style.SUCCESS(f"Seeded {len(SAMPLES)} question(s)."))
