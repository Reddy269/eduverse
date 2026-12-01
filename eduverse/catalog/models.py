from django.db import models, transaction
from django.db.models.functions import Lower
from catalog.interactors.dtos import LessonType

LEARNING_PATH_ITEM_TYPES = {
    "VID" : "video lecture",
    "ART" : "ARTICLE"
}

COURSE_STATUS = {
    "DRA": "in-draft",
    "COM": "completed",
    "REJ": "rejected",
    "PUB": "published",
}

class Category(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length = 20)
    parent = models.ForeignKey(
        "self",
        null=True,
        blank=True,
        on_delete=models.PROTECT
    )
    class Meta:
        constraints = [
            models.UniqueConstraint(
                Lower("name"), "parent",
                name = "unique_parent_child",
            ),
        ]

class Instructor(models.Model):
    id = models.CharField(primary_key=True)
    username = models.CharField(max_length = 20)
    email = models.EmailField(max_length = 150)
    name = models.CharField(max_length = 20)
    dob = models.DateField(null=True, blank=True)
    display_profile_pic = models.ImageField(null=True, blank=True)
    bio = models.TextField()
    expertise = models.TextField()


class Course(models.Model):
    instructor = models.ForeignKey(Instructor, on_delete=models.PROTECT, null=True)
    id = models.CharField(primary_key=True, max_length=20)
    title = models.CharField(max_length=100)
    overview = models.TextField()
    thumbnail_file = models.ImageField(null=True, blank=True)
    preview_file = models.FileField(null=True, blank=True)
    course_metadata = models.JSONField(null=True, blank=True)
    status = models.CharField(max_length = 20, choices = COURSE_STATUS, default=COURSE_STATUS["DRA"])

    def save(self, *args, **kwargs):
        with transaction.atomic():
            super().save(*args, **kwargs)
            if not self.id:
                self.id = f"COR-{self.created_at:%y}-{self.pk:06d}"
                super().save(update_fields=["id"])


class CourseCategory(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

class Item(models.Model):
    course = models.ForeignKey(Course, on_delete=models.PROTECT, blank=True, null=True)
    id = models.AutoField(primary_key=True)
    type = models.CharField(max_length = 4,choices=LEARNING_PATH_ITEM_TYPES)
    title = models.CharField(max_length = 100)
    description = models.TextField()
    file = models.FileField(null=True, blank=True)


'''
class Instructor(models.Model):
    user_id = models.CharField(max_length=16, unique=True, null=True, blank=True, editable=False)
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=150, unique=True)
    dob = models.DateField(null=True, blank=True)
    username = models.CharField(max_length=100, null=True, blank=True, unique=True)
    password = models.CharField(max_length=100, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

'''