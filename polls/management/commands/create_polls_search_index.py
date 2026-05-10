from django.core.management.base import BaseCommand
from django.db import connection

from polls.models import Question


class Command(BaseCommand):
    help = (
        "Create the Atlas Search index defined on polls.Question. "
        "Skipped gracefully when not connected to MongoDB Atlas."
    )

    def handle(self, *args, **opts):
        indexes = [
            i for i in Question._meta.indexes if i.__class__.__name__ == "SearchIndex"
        ]
        if not indexes:
            self.stdout.write("No SearchIndex defined on polls.Question; nothing to do.")
            return
        try:
            with connection.schema_editor() as editor:
                for idx in indexes:
                    try:
                        editor.add_index(Question, idx)
                        self.stdout.write(self.style.SUCCESS(f"Created search index: {idx.name}"))
                    except Exception as exc:
                        self.stdout.write(
                            self.style.WARNING(f"Skipped {idx.name}: {exc}")
                        )
        except Exception as exc:
            self.stdout.write(self.style.WARNING(f"Schema editor unavailable: {exc}"))
