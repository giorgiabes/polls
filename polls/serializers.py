# polls/serializers.py
from rest_framework import serializers
from .models import Question


class QuestionsSerializer(serializers.ModelSerializer):
    class Meta:
        fields = (
            "id",
            "question_text",
            "pub_date",
        )
        model = Question
