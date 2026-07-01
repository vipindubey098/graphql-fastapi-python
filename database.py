from mongoengine import connect

connect(
    db="socialdb",
    host="localhost",
    port=27017
)

print("mongodb connected")