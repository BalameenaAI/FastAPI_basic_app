# Import FastAPI from the fastapi package.
# FastAPI is the framework that we will use to create our web API.
from fastapi import FastAPI


# Create a FastAPI application object.
# This 'app' object will be used to create our API endpoints.
app = FastAPI(
    title="Student Grade System API",
    description="The Simple FastAPI project for the Student Grade System.",
    version="1.0.0"
)


# Create the root endpoint.
# @app.get("/") means:
# When someone sends a GET request to the "/" URL,
# execute the function written immediately below it.

@app.get("/")
def home():
    # Return a Python dictionary.
    # FastAPI automatically converts this dictionary into JSON.
    return {
        "Welcome! You are ready to get started",

        "Every great project starts with a small step. Happy learning!"
    }


# Another GET endpoint with a path parameter.
# {name} means that the student's name will be provided as part of the URL.

@app.get("/greet/{name}")
def greet_student(name: str):
    # Return the student's name along with a personalized message.
    # FastAPI automatically converts this dictionary into JSON.
    return {
        
        f"Hello, {name}!",

         "Keep experimenting, keep learning, and have fun building!"
    }