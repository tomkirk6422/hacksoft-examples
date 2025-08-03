from django.urls import path, include
from api.views.book_list import BookListApi
from api.views.book_create import BookCreateApi
from api.views.tag_list import TagListApi


app_name = 'api'

book_patterns = [
    path('', BookListApi.as_view(), name="list"),
    path('create/', BookCreateApi.as_view(), name='create'),
]

tag_patterns = [
    path('', TagListApi.as_view(), name="list"),
]

urlpatterns = [
    path('books/', include((book_patterns, 'books'))), 
    path('tags/', include((tag_patterns, 'tags'))), 

]


# HOW TO STRUCTURE URLS
# course_patterns = [
#     path('', CourseListApi.as_view(), name='list'),
#     path('<int:course_id>/', CourseDetailApi.as_view(), name='detail'),
#     path('create/', CourseCreateApi.as_view(), name='create'),
#     path('<int:course_id>/update/', CourseUpdateApi.as_view(), name='update'),
#     path(
#         '<int:course_id>/specific-action/',
#         CourseSpecificActionApi.as_view(),
#         name='specific-action'
#     ),
# ]

# urlpatterns = [
#     path('courses/', include((course_patterns, 'courses'))),
# ]