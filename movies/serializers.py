from rest_framework import serializers
from django.db.models import Avg
from movies.models import Move
from genres.serializers import GenreSerializer
from actors.serializers import ActorSerializer


class MoveSerializer(serializers.ModelSerializer):

    class Meta:
        model = Move
        fields = "__all__"

    """
    Qualquer campo pode ser validado no serializer, utiliza-se validate_NOME no nome da função.
    """

    def validate_release_data(self, value):
        if value.year < 1900:
            raise serializers.ValidationError(
                "A data de lançamento não pode ser anterior a 1900.")
        return value

    def validate_resume(self, value):
        if len(value) > 200:
            raise serializers.ValidationError(
                "O resumo não pode ser maior que 200 caracteres.")
        return value


class MovieStatsSerializer(serializers.Serializer):
    total_movies = serializers.IntegerField()
    movies_by_genre = serializers.ListField()
    total_reviews = serializers.IntegerField()
    average_stars = serializers.FloatField()


class MovieListDateilSerializer(serializers.ModelSerializer):
    rate = serializers.SerializerMethodField(read_only=True)
    total_rates = serializers.SerializerMethodField(read_only=True)

    genre = GenreSerializer()
    actors = ActorSerializer(many=True)

    class Meta:
        model = Move
        fields = [
            "id",
            "title",
            "genre",
            "actors",
            "release_data", 
            "rate",
            "total_rates",
            "resume",
        ]

    def get_rate(self, obj):
        """
        obj.aggregate.(Avg('stars'))['stars__avg'] faz a consulta e adiciona um campo extra com a média. No final seleciona
        somente o campo extra como retorno
        """
        rate = obj.reviews.aggregate(Avg("stars"))["stars__avg"]
        if rate:
            return round(rate, 1)
        return None

    def get_total_rates(self, obj):
        rates = obj.reviews.all().count()

        if rates:
            return rates

        return None
