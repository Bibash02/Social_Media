from django.urls import path
from .views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('signup', signup, name="signup"),
    path('signin', signin, name="signin"),
    path('signout', signout, name="signout"),
    path('dashboard', dashboard, name="dashboard"),

    # Post related
    path('upload-post/', upload_post, name="upload_post"),
    path('like/<int:post_id>/', like_post, name="like_post"),
    path('comment/<int:post_id>/', add_comment, name="add_comment"),

    # Story related
    path('upload-story/', upload_story, name="upload_story"),
    path('setting', user_settings, name='setting'),
    path('profile>', profile, name='profile'),
    path('profile/<int:user_id>', user_profile, name='user_profile'),
    path('follow/<int:user_id>', follow, name="follow"),
    path('search', search, name="search")
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
