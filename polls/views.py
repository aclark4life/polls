from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import DetailView as _DetailView
from django.views.generic import ListView, TemplateView

from .models import Question


class IndexView(ListView):
    template_name = "polls/index.html"
    context_object_name = "latest_question_list"

    def get_queryset(self):
        return Question.objects.order_by("-pub_date")[:5]


class DetailView(_DetailView):
    model = Question
    template_name = "polls/detail.html"


class ResultsView(_DetailView):
    model = Question
    template_name = "polls/results.html"


def vote(request, pk):
    question = get_object_or_404(Question, pk=pk)
    try:
        index = int(request.POST["choice"])
        choice = question.choices[index]
    except (KeyError, ValueError, IndexError):
        return HttpResponseRedirect(reverse("polls:detail", args=(question.pk,)))
    choice.votes = (choice.votes or 0) + 1
    question.choices[index] = choice
    question.save()
    return HttpResponseRedirect(reverse("polls:results", args=(question.pk,)))


class SearchView(TemplateView):
    template_name = "polls/search.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        q = (self.request.GET.get("q") or "").strip()
        ctx["q"] = q
        ctx["results"] = []
        ctx["mode"] = "none"
        if not q:
            return ctx
        try:
            from django_mongodb_backend.expressions.search import SearchText
            qs = Question.objects.annotate(
                _search=SearchText("polls_question_search", q)
            )
            ctx["results"] = list(qs)
            ctx["mode"] = "atlas"
        except Exception:
            ctx["results"] = list(
                Question.objects.filter(question_text__icontains=q)
            )
            ctx["mode"] = "fallback"
        return ctx


class AnalyticsView(TemplateView):
    template_name = "polls/analytics.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        pipeline = [
            {
                "$project": {
                    "question_text": 1,
                    "pub_date": 1,
                    "choices": 1,
                    "tags": 1,
                    "year": {"$year": "$pub_date"},
                    "votes": {"$sum": "$choices.votes"},
                }
            },
            {"$sort": {"pub_date": -1}},
        ]
        questions = list(Question.objects.raw_aggregate(pipeline))
        per_year = {}
        for q in questions:
            per_year.setdefault(q.year, 0)
            per_year[q.year] += q.votes
        ctx["questions"] = questions
        ctx["per_year"] = sorted(per_year.items())
        return ctx
