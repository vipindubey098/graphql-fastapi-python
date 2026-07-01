from mongoengine import (
    Document,
    StringField,
    ListField,
    ReferenceField
)


class Post(Document):

    title = StringField(required=True)

    content = StringField(required=True)


class User(Document):

    name = StringField(required=True)

    email = StringField(required=True)

    posts = ListField(
        ReferenceField(Post),
        default=[]
    )