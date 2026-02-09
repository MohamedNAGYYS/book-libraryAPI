from rest_framework.permissions import BasePermission

class IsOwner(BasePermission):
    def has_object_permission(self, request, view, obj ):
        return obj.user == request.user
    

# My Notes
"""
That is called Authorization
Here I check if current user is allowed to do something or not. 


Authentication VS Authorization
1. Authentication = It is like 'You have an id ?? If yes, okay you can get inside. If No, sorry you cannot!'

2. Authorization = It is like 'You are inside already, but you are allowed to do that ?? If yes, you can. If not, no you cannot do it and 
do something else you are allowed to do'

def has_object_permission(request (user's requset), view, obj (the model --> Library))
return obj.user == request.user (if user inside Library model is the same or current user who sent that request, okay let them) 

IF user not allowed, they will get 403 fobidden, not 401. 
403 forbidden for checking if they are allowed or not
401 for checking if they are authenticated or not

"""
