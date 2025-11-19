from django.urls import path, include
from .views import *

urlpatterns = [
    # simple profile view used by allauth as a redirect target
    path('accounts/profile/', profile_view, name='account_profile'),
    path('', chat_view, name="home"),
    path('chat/<username>', get_or_create_chatroom, name="start-chat"),
    path('chat/room/<chatroom_name>', chat_view, name="chatroom"),
    path('chat/new_groupchat/', create_groupchat, name="new-groupchat"),
    path('chat/edit/<chatroom_name>', chatroom_edit_view, name="edit-chatroom"),
    path('chat/delete/<chatroom_name>', chatroom_delete_view, name="chatroom-delete"),
    path('chat/leave/<chatroom_name>', chatroom_leave_view, name="chatroom-leave"),
    path('chat/fileupload/<chatroom_name>', chat_file_upload, name="chat-file-upload"),
    # Include account routes (django-allauth) so /accounts/login/ works
    path('accounts/', include('allauth.urls')),
]
