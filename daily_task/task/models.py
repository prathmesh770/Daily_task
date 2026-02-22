import django.db.models as models   #this line imports the models module from Django's database library.
from django.contrib.auth.models import User

 #it is used to import the User model from Django's built-in authentication system. 
 # This allows you to create relationships between your models and the User model, such as associating tasks with specific users.

class Task(models.Model):   #This line defines a new model class called "task" that inherits from Django's base Model class. 
    srno = models.AutoField(primary_key=True,auto_created=True)
     #This line defines a field called "srno" which is an AutoField.
    
    title = models.CharField(max_length=100) 
    #This line defines a field called "title" which is a CharField with a maximum length of 100 characters.

    date = models.DateField(auto_now_add=True) #This line defines a field called "date" which is a DateField, used to store date values.

    user =models.ForeignKey(User,on_delete=models.CASCADE)
    #This line defines a foreign key relationship to the User model.


    def __str__(self):
        return self.title