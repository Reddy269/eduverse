from catalog.models import Category
from django.shortcuts import render
from django.http import HttpResponse
from catalog.interactors.dtos import RequestDraftCourseDTO
from catalog.interactors.core.course import CreatCourseDraftInteractor,CategoryRules
from catalog.adapters.storages import CourseStorage,CategoryStorage


def draft_view(request,course_id = None):
    request.session["course_id"] = course_id
    if course_id is None:


        if request.method == 'POST':
            create_draft_interactor = CreatCourseDraftInteractor(category_storage=CategoryStorage(),
                                                                 course_storage=CourseStorage(),
                                                                 category_rules=CategoryRules(category_storage=CategoryStorage())
                                                                 )
            # categories are the category id's given by us
            request_create_draft = RequestDraftCourseDTO(
                title=request.POST["title"].strip(),
                overview=request.POST.get("description", "").strip(),
                category=(request.POST["category"]),
                thumbnail_file=request.FILES.get("thumbnail"),
            )


        # call interactor to create draft : instantiates an entry in the db with unique course_id

        # redirect to update draft view along with course_id ; this time it has to verify if the instructor_id linked with the course_id matches the sessions id storedas cookies

            return HttpResponse(f"course drafting initiated :{request_create_draft.title},overview:{request_create_draft.overview},category:{request_create_draft.category},thumbnail:{request_create_draft.thumbnail_file}")


        category = []
        for c in Category.objects.filter(parent_id__isnull=True):
            category.append(c)
        return render(request, "course/draft_form_L1.html", {
            "categories": category,  # objects or dicts with .id and .name
        })

    else:
        # first call interactor that checks if sessions id matches with the instructor_id tied up with the course, if not raise invalid session
        if request.method == 'POST':
            # then deal with the rest based on the post request
            # the post request could be either updating draft or completing the draft(status change) : 2 paths dealt with accordingly
            pass
        # return the html form which should give the instructor a bunch of options
        return HttpResponse("course drafting initiated ")