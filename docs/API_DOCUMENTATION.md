# API Documentation

This document provides detailed information about the API endpoints for managing posts, comments, and likes within communities. It serves as a reference for developers interacting with the backend services.

---

## Table of Contents

- [Posts](#posts)
    - [Get a Post](#get-a-post)
    - [Create a Post](#create-a-post)
    - [Update a Post](#update-a-post)
    - [Delete a Post](#delete-a-post)
- [Comments](#comments)
    - [Get Comments for a Post](#get-comments-for-a-post)
    - [Get a Comment by ID](#get-a-comment-by-id)
    - [Create a Comment](#create-a-comment)
    - [Delete a Comment](#delete-a-comment)
- [Likes](#likes)
    - [Get Likes for a Post](#get-likes-for-a-post)
    - [Get Likes for a Comment](#get-likes-for-a-comment)
    - [Like a Post](#like-a-post)
    - [Unlike a Post](#unlike-a-post)
    - [Like a Comment](#like-a-comment)
    - [Unlike a Comment](#unlike-a-comment)
- [Error Handling](#error-handling)
- [Data Models (Summary)](#data-models-summary)
    - [Post](#post)
    - [Comment](#comment)
    - [Like](#like)
- [Notes](#notes)

---

## Posts

### Get a Post

- **Endpoint**: `GET /api/community/<community_id>/post/<post_id>`
- **Description**: Retrieve a specific post by its ID within a community.
- **Path Parameters**:
    - `community_id` (string): ID of the community.
    - `post_id` (string): ID of the post to retrieve.
- **Responses**:
    - **200 OK**: Returns the post data in JSON format.
    - **404 Not Found**: Post not found.

---

### Create a Post

- **Endpoint**: `POST /api/community/<community_id>/post`
- **Description**: Create a new post within a community.
- **Path Parameters**:
    - `community_id` (string): ID of the community.
- **Request Body** (JSON):
    - **Required**:
        - `title` (string): Title of the post.
        - `content` (string): Content of the post.
        - `author_id` (int): ID of the user creating the post.
    - **Optional**:
        - Additional fields as defined in the `Post` model.
- **Responses**:
    - **201 Created**: Post created successfully. Returns a message and the created post data.
    - **400 Bad Request**: Invalid input data.

---

### Update a Post

- **Endpoint**: `PUT /api/community/<community_id>/post/<post_id>`
- **Description**: Update an existing post.
- **Path Parameters**:
    - `community_id` (string): ID of the community.
    - `post_id` (string): ID of the post to update.
- **Request Body** (JSON):
    - **Optional**: Fields to update (e.g., `title`, `content`).
- **Responses**:
    - **200 OK**: Post updated successfully. Returns a message and the updated post data.
    - **400 Bad Request**: Invalid input data.
    - **404 Not Found**: Post not found.

---

### Delete a Post

- **Endpoint**: `DELETE /api/community/<community_id>/post/<post_id>`
- **Description**: Delete a post.
- **Path Parameters**:
    - `community_id` (string): ID of the community.
    - `post_id` (string): ID of the post to delete.
- **Responses**:
    - **200 OK**: Post deleted successfully.
    - **404 Not Found**: Post not found.

---

## Comments

### Get Comments for a Post

- **Endpoint**: `GET /api/community/<community_id>/post/<post_id>/comments`
- **Description**: Retrieve all comments for a specific post.
- **Path Parameters**:
    - `community_id` (string): ID of the community.
    - `post_id` (string): ID of the post.
- **Responses**:
    - **200 OK**: Returns a list of comments in JSON format.
    - **404 Not Found**: Post not found.

---

### Get a Comment by ID

- **Endpoint**: `GET /api/community/<community_id>/post/<post_id>/comment/<id>`
- **Description**: Retrieve a specific comment by its ID.
- **Path Parameters**:
    - `community_id` (string): ID of the community.
    - `post_id` (string): ID of the post.
    - `id` (string): ID of the comment to retrieve.
- **Responses**:
    - **200 OK**: Returns the comment data in JSON format.
    - **404 Not Found**: Comment not found.

---

### Create a Comment

- **Endpoint**: `POST /api/community/<community_id>/post/<post_id>/comment`
- **Description**: Add a new comment to a post.
- **Path Parameters**:
    - `community_id` (string): ID of the community.
    - `post_id` (string): ID of the post.
- **Request Body** (JSON):
    - **Required**:
        - `content` (string): Content of the comment.
        - `user_id` (int): ID of the user making the comment.
    - **Optional**:
        - `reply_to` (int): ID of the parent comment (for replies).
- **Responses**:
    - **201 Created**: Comment created successfully. Returns a message and the created comment data.
    - **400 Bad Request**: Invalid input data.
    - **404 Not Found**:
        - Post not found.
        - Parent comment not found (if `reply_to` is provided).

---

### Delete a Comment

- **Endpoint**: `DELETE /api/community/<community_id>/post/<post_id>/comment/<id>`
- **Description**: Delete a comment.
- **Path Parameters**:
    - `community_id` (string): ID of the community.
    - `post_id` (string): ID of the post.
    - `id` (string): ID of the comment to delete.
- **Responses**:
    - **200 OK**: Comment deleted successfully.
    - **404 Not Found**: Comment not found.

---

## Likes

### Get Likes for a Post

- **Endpoint**: `GET /api/community/<community_id>/post/<post_id>/likes`
- **Description**: Retrieve all likes for a specific post.
- **Path Parameters**:
    - `community_id` (string): ID of the community.
    - `post_id` (string): ID of the post.
- **Responses**:
    - **200 OK**: Returns a list of likes in JSON format.
    - **404 Not Found**: Post not found.

---

### Get Likes for a Comment

- **Endpoint**: `GET /api/community/<community_id>/post/<post_id>/comment/<comment_id>/likes`
- **Description**: Retrieve all likes for a specific comment.
- **Path Parameters**:
    - `community_id` (string): ID of the community.
    - `post_id` (string): ID of the post.
    - `comment_id` (string): ID of the comment.
- **Responses**:
    - **200 OK**: Returns a list of likes in JSON format.
    - **404 Not Found**: Comment not found.

---

### Like a Post

- **Endpoint**: `POST /api/community/<community_id>/post/<post_id>/like`
- **Description**: Like a post.
- **Path Parameters**:
    - `community_id` (string): ID of the community.
    - `post_id` (string): ID of the post.
- **Request Body** (JSON):
    - **Required**:
        - `user_id` (string): ID of the user liking the post.
- **Responses**:
    - **200 OK**: Post liked successfully.
    - **400 Bad Request**: Invalid input data.
    - **404 Not Found**: Post not found.

---

### Unlike a Post

- **Endpoint**: `POST /api/community/<community_id>/post/<post_id>/unlike`
- **Description**: Remove a like from a post.
- **Path Parameters**:
    - `community_id` (string): ID of the community.
    - `post_id` (string): ID of the post.
- **Request Body** (JSON):
    - **Required**:
        - `user_id` (string): ID of the user unliking the post.
- **Responses**:
    - **200 OK**: Post unliked successfully.
    - **400 Bad Request**: Invalid input data.
    - **404 Not Found**: Like not found.

---

### Like a Comment

- **Endpoint**: `POST /api/community/<community_id>/post/<post_id>/comment/<comment_id>/like`
- **Description**: Like a comment.
- **Path Parameters**:
    - `community_id` (string): ID of the community.
    - `post_id` (string): ID of the post.
    - `comment_id` (string): ID of the comment.
- **Request Body** (JSON):
    - **Required**:
        - `user_id` (string): ID of the user liking the comment.
- **Responses**:
    - **200 OK**: Comment liked successfully.
    - **400 Bad Request**: Invalid input data.
    - **404 Not Found**: Comment not found.

---

### Unlike a Comment

- **Endpoint**: `POST /api/community/<community_id>/post/<post_id>/comment/<comment_id>/unlike`
- **Description**: Remove a like from a comment.
- **Path Parameters**:
    - `community_id` (string): ID of the community.
    - `post_id` (string): ID of the post.
    - `comment_id` (string): ID of the comment.
- **Request Body** (JSON):
    - **Required**:
        - `user_id` (string): ID of the user unliking the comment.
- **Responses**:
    - **200 OK**: Comment unliked successfully.
    - **400 Bad Request**: Invalid input data.
    - **404 Not Found**: Like not found.

---

## Error Handling

- **400 Bad Request**: 
- - The request was invalid or cannot be served. An error message explaining the reason is returned.
- **404 Not Found**: 
- - The requested resource could not be found. This applies to posts, comments, and likes that do not exist.
- **ValueError Exceptions**: 
- - Returned as a 400 Bad Request with the exception message.

---

## Data Models (Summary)

### Post

```python
class Post:
    def __init__(
        self,
        id: str or None,
        community_id: int,
        title: str,
        content: str,
        author: int,
        created_at: datetime = None,
        updated_at: datetime = None
    ):
        ...
```

- **Fields**:
    - `id` (string): Unique identifier.
    - `community_id` (int): ID of the community the post belongs to.
    - `title` (string): Title of the post.
    - `content` (string): Content of the post.
    - `author_id` (int): ID of the user who created the post.
    - `created_at` (datetime): Timestamp of creation.
    - `updated_at` (datetime): Timestamp of last update.

### Comment

```python
class Comment:
    def __init__(
        self,
        id: str or None,
        content: str,
        user_id: int,
        post_id: int or None,
        reply_to: int or None,
        created_at: datetime or None
    ):
        ...
```

- **Fields**:
    - `id` (string): Unique identifier.
    - `content` (string): Content of the comment.
    - `user_id` (int): ID of the user who made the comment.
    - `post_id` (int or None): ID of the post the comment belongs to.
    - `reply_to` (int or None): ID of the parent comment (for replies).
    - `created_at` (datetime): Timestamp of creation.
    - `replies` (list of `Comment`): List of replies to the comment.

### Like

```python
class Like:
    def __init__(
        self,
        id: str or None,
        user_id: str,
        post_id: str or None,
        comment_id: str or None,
        created_at: datetime or None
    ):
        ...
```

- **Fields**:
    - `id` (string): Unique identifier.
    - `user_id` (string): ID of the user who liked.
    - `post_id` (string or None): ID of the post liked.
    - `comment_id` (string or None): ID of the comment liked.
    - `created_at` (datetime): Timestamp of when the like was made.

---

This documentation aims to provide a clear and concise reference for developers interacting with the API endpoints for posts, comments, and likes within communities. Please ensure to adhere to the required request and response formats to facilitate seamless integration.
