from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.core.exceptions import ValidationError


class Movie(models.Model):
    title = models.CharField(max_length=100)
    synopsis = models.TextField(max_length=1000, blank=False)
    genre = models.TextField(max_length=20)
    director = models.TextField(max_length=100)
    release_year = models.IntegerField(
        validators=[MinValueValidator(1900, message="The year of release must not be earlier than 1900")]
    )
    duration = models.IntegerField(
        validators=[
            MinValueValidator(1, message="The duration must be between 1 and 500 minutes"),
            MaxValueValidator(500, message="The duration must be between 1 and 500 minutes"),
        ]
    )
    release_date = models.DateField()# Release date (calendar field)
    announcement_date = models.DateField() # Announcement date (calendar field)
    has_subtitles = models.BooleanField(default=False)# Does the movie have subtitles? (yes/no)
    subtitles_language = models.CharField(max_length=50, blank=True, null=True)# Subtitle language (only required if has_subtitles = True)
    imdb = models.URLField(blank=True, null=True)    # IMDB link (optional)
    rating = models.DecimalField( # Movie rating from 0.0 to 10.0
        max_digits=3,
        decimal_places=1,
        validators=[
            MinValueValidator(0.0, message="The average rating must be between 0,0 and 10,0"),
            MaxValueValidator(10.0, message="The average rating must be between 0,0 and 10,0"),
        ],
        blank=True,
        null=True,
    )

    def __str__(self):# Custom validation rules
        return self.title

    def clean(self):
        errors = {}

         # Announcement date must be before release date
        if self.announcement_date and self.release_date:
            if self.announcement_date >= self.release_date:
                errors["announcement_date"] = ValidationError(
                    "The announcement date must be before the release date"
                )

         # If movie has subtitles, language must be specified
        if self.has_subtitles:
            if not self.subtitles_language:
                errors["subtitles_language"] = ValidationError("Please specify a language")
        else:
               # If movie has no subtitles, language must be empty
            if self.subtitles_language:
                errors["subtitles_language"] = ValidationError(
                    "Subtitles language should be empty if there are no subtitles"
                )

         # Year must be 1900 or higher
        if self.release_year and self.release_year < 1900:
            errors["release_year"] = ValidationError(
                "The year of release must not be earlier than 1900"
            )

        # Rating must be between 0 and 10
        if self.rating is not None and (self.rating < 0 or self.rating > 10):
            errors["rating"] = ValidationError("The average rating must be between 0,0 and 10,0")

        if errors:
            raise ValidationError(errors)
