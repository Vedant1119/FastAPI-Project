from fastapi import FastAPI # Core model in which we will build our ApI
from pydantic import BaseModel # Data validation and settings management using Python type annotations
from typing import List 


app = FastAPI() # Create an instance of the FastAPI class
 # we will create two model for this the one which will send the data to the API 
 # and the other which will receive the data from the API

class Maddy(BaseModel):
    id: int
    name : str
    origin: str

    # This is the basic structure of the Maddy- model which will be used to send data to the API. 
    # It has three attributes: id, name, and origin.
    # thsi structures are usually very complex and can have many attributes and methods. 
    # But for this example, we will keep it simple.
maddies : List[Maddy] = []


# Fastapi majorly uses the Decorators to define the routes and the methods for the API.
# Decoators are a way to modify the behavior of a function or a class. 
# In FastAPI, we use decorators to define the routes and the methods for the API.

@app.get("/") # This is a decorator with "/"" as a route address and get as a method name.
# We use get method when we want to retrieve data from the API.
def read_root(): # This is a method definition, we can name it as per our choice. 
    return {"Welcome to the Maddy API. This is a home route"}
@app.get("/maddies") # This is a decorator with "/maddies" as a route address and get as a method name.
def get_maddies():
    return maddies 
@app.post("/maddies") # This is a decorator with "/maddies" as a route name and post as a methiod name.
# We usually use post method when we want to send data too the API.
def add_maddies(maddy : Maddy): # Here we are defining a method which will take a parameter of type Maddy.
    # using the pydantic library we can define the type of the parameter which we are passing to the method.
    maddies.append(maddy)  # This method will return the list of maddies which we have defined above.
    return {"Message": "Maddy added successfully", "Maddy": maddy} 
    # This method will return a message and the maddy which we have added to the list.

@app.put("/maddies/{maddy_id}") # This is a decorator with "/maddies/{maddy_id}" as a route name 
#and put as a method name.
def update_maddy(maddy_id:int, updated_maddy: Maddy):
    # This method will take two parameters, maddy_id and updated_maddy.
    # The maddy_id is an integer which will be used to identify the maddy which we want to update.
    # The updated_maddy is of type Maddy which will be used to update the maddy.
    for index, maddy in enumerate(maddies): # This is a for loop which will iterate through the list of maddies.
        # The enumerate function will return the index and the maddy objects.
        # # In layman terms, it will return the position of the maddy in the list and the maddy object itself.
        # the index will return the position of the maddy in the list and the maddy object will return the maddy object itself.
        # we use the enumerate function to get the index of the maddy which we want to update.
        if maddy.id == maddy_id: # This is a conditional statement which will check if the maddy_id is equal to the id of the maddy object.
            maddies[index] = updated_maddy # this conditional statement will update the maddy object in the list with the updated maddy object.
            return updated_maddy # This method will return the updated maddy object.
    return{"Error": "Maddy not found"} # This is a return statement which will return an error message if the maddy_id is not found in the list of maddies.


# Now we have add, put and update methods for our API, We want to add a delete method for our API.
# we will use the delete method to delete a madddy from the list of maddies.

@app.delete('/maddies/{maddy_id}')
def delete_maddy(maddy_id:int):
    for index ,maddy in enumerate(maddies):
        if maddy.id == maddy_id:
            deleted_maddy = maddies.pop(index)
            return deleted_maddy

    return{"Error": "Maddy not found"}


# now how we can run this API, we can run this API using the command line or terminal.
# Command to run the API is uvicorn app:app --reload. But for that we need to install uvicorn first.
#  We can install uvicorn using the command pip install uvicorn.
# the in terminal we can run the command uvicorn app:app --reload. 
# This command will run the API on the localhost and the port number will be 8000. 
# Click on the link given in the terminal to open the API in the browser.
# After that we can test the API using the Swagger UI which is provided by FastAPI.
