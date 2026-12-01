from django.http import HttpResponse
from django.shortcuts import render

def courses(request):
    user_id = request.session.get('user_id')
    # get the CourseCardDTOS for all courses related to each of the categories: dra,com ... and the final output data should
    # look like the sample data given below
    data = {}
    return render(request, "course/my_courses.html",{"courses":data})

"""
data should look like this:
 data = {
    "PUB": [
        {
            "id": 1,
            "title": "Python for Beginners",
            "overview": "Variables, loops, functions and your first small projects.",
            "category": ["Development", "Python"],
            "thumbnail_image": "/media/thumbnails/python.png",
        },
        {
            "id": 2,
            "title": "SQL in a Weekend",
            "overview": None,
            "category": ["IT & Software"],
            "thumbnail_image": None,
        },
    ],
    "COM": [
        {
            "id": 3,
            "title": "Intro to Computer Architecture",
            "overview": "CPU, memory hierarchy, pipelining and the instruction cycle.",
            "category": ["IT & Software", "Fundamentals"],
            "thumbnail_image": "/media/thumbnails/arch.png",
        },
    ],
    "DRA": [],
    "REJ": [],
}
"""