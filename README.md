# polls

A Django tutorial-style polls app that demonstrates several
[django-mongodb-backend](https://github.com/mongodb-labs/django-mongodb-backend)
features.

## MongoDB features demonstrated

| Feature                       | Where                              |
| ----------------------------- | ---------------------------------- |
| `EmbeddedModel` / `EmbeddedModelArrayField` | `polls/models.py` — `Choice` embedded in `Question.choices` |
| `ArrayField`                  | `polls/models.py` — `Question.tags`              |
| `ObjectIdAutoField`           | `polls/apps.py` (`default_auto_field`)           |
| `MongoManager.raw_aggregate`  | `polls/views.py` — `AnalyticsView`               |
| `SearchIndex` + `SearchText`  | `polls/models.py` (`Meta.indexes`), `polls/views.py` (`SearchView`) |

## Install

From a Django project's virtualenv:

```
pip install -e ../polls
```

## Add to your project

```python
# settings.py
INSTALLED_APPS += ["polls"]

# urls.py
urlpatterns += [path("polls/", include("polls.urls"))]
```

Then:

```
python manage.py makemigrations polls
python manage.py migrate
python manage.py seed_polls
```

Visit `/polls/`.

## Atlas Search

`Question.Meta.indexes` defines a `SearchIndex`. On MongoDB Atlas, the
`SearchView` (`/polls/search/?q=...`) uses `SearchText` against that index.
On a local replica set, `$search` is not available; the view falls back to
`Question.objects.filter(question_text__icontains=q)` and shows a banner
indicating the fallback mode. To create the index on Atlas after migrations,
run:

```
python manage.py create_polls_search_index
```

## Caveats

- The admin renders `EmbeddedModelArrayField` as JSON in a textarea by
  default — sufficient for the tutorial, but not user-friendly.
- `vote` identifies the chosen `Choice` by list index from the form. The
  embedded list is assumed not to be reordered between GET and POST.
- `Question.objects` is a `MongoManager`; callers that expect a stock
  `django.db.models.Manager` should be adjusted.

## License

MIT — see `LICENSE`.
