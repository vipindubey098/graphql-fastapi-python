from fastapi import FastAPI

from strawberry.fastapi import GraphQLRouter

import database

from schema import schema

# Create FastAPI app
app = FastAPI()


# GraphQL router
graphql_app = GraphQLRouter(schema)

# Add GraphQL endpoint
app.include_router(
    graphql_app,
    prefix="/graphql"
)

@app.get("/")
def home():

    return {
        "message": "FastAPI GraphQL MongoEngine App"
    }