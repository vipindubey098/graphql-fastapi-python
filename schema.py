import strawberry

from typing import List, Optional

from models import User as UserModel
from models import Post as PostModel


# =====================================================
# GraphQL TYPES
# =====================================================

@strawberry.type
class PostType:

    id: str

    title: str

    content: str


@strawberry.type
class UserType:

    id: str

    name: str

    email: str

    posts: List[PostType]


# =====================================================
# QUERY SECTION
# =====================================================

@strawberry.type
class Query:

    # ---------------------------------------------
    # GET ALL USERS
    # ---------------------------------------------
    @strawberry.field
    def users(self) -> List[UserType]:

        users = UserModel.objects()

        result = []

        for user in users:

            result.append(
                UserType(
                    id=str(user.id),
                    name=user.name,
                    email=user.email,
                    posts=[
                        PostType(
                            id=str(post.id),
                            title=post.title,
                            content=post.content
                        )
                        for post in user.posts
                    ]
                )
            )

        return result

    # ---------------------------------------------
    # GET SINGLE USER
    # ---------------------------------------------
    @strawberry.field
    def user(self, user_id: str) -> UserType:

        user = UserModel.objects.get(id=user_id)

        return UserType(
            id=str(user.id),
            name=user.name,
            email=user.email,
            posts=[
                PostType(
                    id=str(post.id),
                    title=post.title,
                    content=post.content
                )
                for post in user.posts
            ]
        )


# =====================================================
# MUTATION SECTION
# =====================================================

@strawberry.type
class Mutation:

    # ---------------------------------------------
    # CREATE USER
    # ---------------------------------------------
    @strawberry.mutation
    def create_user(
        self,
        name: str,
        email: str
    ) -> UserType:

        user = UserModel(
            name=name,
            email=email
        )

        user.save()

        return UserType(
            id=str(user.id),
            name=user.name,
            email=user.email,
            posts=[]
        )

    # ---------------------------------------------
    # CREATE POST
    # ---------------------------------------------
    @strawberry.mutation
    def create_post(
        self,
        user_id: str,
        title: str,
        content: str
    ) -> UserType:

        user = UserModel.objects.get(id=user_id)

        post = PostModel(
            title=title,
            content=content
        )

        post.save()

        # Safe check
        if not hasattr(user, "posts"):
            user.posts = []

        user.posts.append(post)

        user.save()

        return UserType(
            id=str(user.id),
            name=user.name,
            email=user.email,
            posts=[
                PostType(
                    id=str(p.id),
                    title=p.title,
                    content=p.content
                )
                for p in user.posts
            ]
        )

    # ---------------------------------------------
    # DELETE USER
    # ---------------------------------------------
    @strawberry.mutation
    def delete_user(self, user_id: str) -> bool:

        user = UserModel.objects.get(id=user_id)

        user.delete()

        return True
    
    # ---------------------------------------------
    # UPDATE USER
    # ---------------------------------------------
    @strawberry.mutation
    def update_user(
        self,
        user_id: str,
        name: Optional[str] = None,
        email: Optional[str] = None
    ) -> UserType:

        user = UserModel.objects.get(
            id=user_id
        )

        # Update only if provided
        if name:
            user.name = name

        if email:
            user.email = email

        user.save()

        return UserType(
            id=str(user.id),
            name=user.name,
            email=user.email,

            posts=[
                PostType(
                    id=str(post.id),
                    title=post.title,
                    content=post.content
                )
                for post in user.posts
            ]
        )


# =====================================================
# FINAL GRAPHQL SCHEMA
# =====================================================

schema = strawberry.Schema(
    query=Query,
    mutation=Mutation
)