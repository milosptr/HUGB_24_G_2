# API Documentation

This document provides detailed information about the API endpoints for managing posts, comments, likes, chats, matches, users, and geolocation within communities. It serves as a reference for developers interacting with the backend services.

---

## Table of Contents

- [Post Endpoints](#post-endpoints)
  - [Get Post](#get-post)
  - [Create Post](#create-post)
  - [Update Post](#update-post)
  - [Delete Post](#delete-post)
  - [Join Community](#join-community)
- [Comment Endpoints](#comment-endpoints)
  - [Get Post Comments](#get-post-comments)
  - [Get Comment by ID](#get-comment-by-id)
  - [Create Comment](#create-comment)
  - [Delete Comment](#delete-comment)
- [Community Endpoints](#community-endpoints)
  - [Create Community](#create-community)
  - [Get Community by ID](#get-community-by-id)
  - [Update Community](#update-community)
- [Like Endpoints](#like-endpoints)
  - [Get Post Likes](#get-post-likes)
  - [Get Comment Likes](#get-comment-likes)
  - [Like Post](#like-post)
  - [Unlike Post](#unlike-post)
  - [Like Comment](#like-comment)
  - [Unlike Comment](#unlike-comment)
- [Chat Endpoints](#chat-endpoints)
  - [Create Chat](#create-chat)
  - [Get Chat](#get-chat)
  - [Send Message](#send-message)
  - [Get Messages](#get-messages)
  - [Get and Mark Messages as Seen](#get-and-mark-messages-as-seen)
  - [Edit Message](#edit-message)
  - [Delete Message](#delete-message)
  - [Create Community Chat](#create-community-chat)
- [Matching Endpoints](#matching-endpoints)
  - [Get Potential Matches](#get-potential-matches)
  - [Swipe Right](#swipe-right)
  - [Swipe Left](#swipe-left)
  - [Check If Matched](#check-if-matched)
  - [Get Match List](#get-match-list)
  - [Block Match](#block-match)
  - [Remove Match](#remove-match)
- [User Endpoints](#user-endpoints)
  - [Register User](#register-user)
  - [Login User](#login-user)
  - [Update Minimum Tags Required](#update-minimum-tags-required)
  - [Update User](#update-user)
  - [Change Password](#change-password)
  - [Delete User](#delete-user)
  - [Find Users Within Radius](#find-users-within-radius)
- [GeoService Endpoints](#geoservice-endpoints)
  - [Get Location by Country and Zip Code](#get-location-by-country-and-zip-code)
  - [Get Coordinates by Country and Zip Code](#get-coordinates-by-country-and-zip-code)

---

## Post Endpoints

### Get Post

- **Endpoint**: `/api/community/<community_id>/post/<post_id>`
- **Methods**: GET
- **Description**: Retrieve a post by its ID within a specific community.

---

### Create Post

- **Endpoint**: `/api/community/<community_id>/post`
- **Methods**: POST
- **Authentication**: Required
- **Description**: Create a new post within a specific community.

---

### Update Post

- **Endpoint**: `/api/community/<community_id>/post/<post_id>`
- **Methods**: PUT
- **Authentication**: Required
- **Description**: Update an existing post within a specific community.

---

### Delete Post

- **Endpoint**: `/api/community/<community_id>/post/<post_id>`
- **Methods**: DELETE
- **Authentication**: Required
- **Description**: Delete a post within a specific community.

---

### Join Community

- **Endpoint**: `/api/community/<community_id>/member/<user_id>`
- **Methods**: PUT
- **Authentication**: Required
- **Description**: Join a community as a registered user; updates the members property of the community.

---

## Comment Endpoints

### Get Post Comments

- **Endpoint**: `/api/community/<community_id>/post/<post_id>/comments`
- **Methods**: GET
- **Description**: Retrieve all comments for a specific post within a community.

---

### Get Comment by ID

- **Endpoint**: `/api/community/<community_id>/post/<post_id>/comment/<id>`
- **Methods**: GET
- **Description**: Retrieve a specific comment by its ID within a post.

---

### Create Comment

- **Endpoint**: `/api/community/<community_id>/post/<post_id>/comment`
- **Methods**: POST
- **Authentication**: Required
- **Description**: Create a new comment on a post within a community.

---

### Delete Comment

- **Endpoint**: `/api/community/<community_id>/post/<post_id>/comment/<id>`
- **Methods**: DELETE
- **Authentication**: Required
- **Description**: Delete a comment within a post.

---

## Community Endpoints

### Create Community

- **Endpoint**: `/api/community/create`
- **Methods**: POST
- **Authentication**: Required
- **Description**: Create a new community.

---

### Get Community by ID

- **Endpoint**: `/api/community/<community_id>`
- **Methods**: GET
- **Description**: Retrieve a community by its ID.

---

### Update Community

- **Endpoint**: `/api/community/<community_id>`
- **Methods**: PUT
- **Authentication**: Required
- **Description**: Update a community's information.

---

## Like Endpoints

### Get Post Likes

- **Endpoint**: `/api/community/<community_id>/post/<post_id>/likes`
- **Methods**: GET
- **Description**: Retrieve all likes for a specific post.

---

### Get Comment Likes

- **Endpoint**: `/api/community/<community_id>/post/<post_id>/comment/<comment_id>/likes`
- **Methods**: GET
- **Description**: Retrieve all likes for a specific comment.

---

### Like Post

- **Endpoint**: `/api/community/<community_id>/post/<post_id>/like`
- **Methods**: POST
- **Authentication**: Required
- **Description**: Like a post within a community.

---

### Unlike Post

- **Endpoint**: `/api/community/<community_id>/post/<post_id>/unlike`
- **Methods**: POST
- **Authentication**: Required
- **Description**: Unlike a post within a community.

---

### Like Comment

- **Endpoint**: `/api/community/<community_id>/post/<post_id>/comment/<comment_id>/like`
- **Methods**: POST
- **Authentication**: Required
- **Description**: Like a comment within a post.

---

### Unlike Comment

- **Endpoint**: `/api/community/<community_id>/post/<post_id>/comment/<comment_id>/unlike`
- **Methods**: POST
- **Authentication**: Required
- **Description**: Unlike a comment within a post.

---

## Chat Endpoints

### Create Chat

- **Endpoint**: `/api/<sender_id>/chat/<receiver_id>`
- **Methods**: POST
- **Description**: Create a chat between two matched users and return the chat.

---

### Get Chat

- **Endpoint**: `/api/chat/<chat_id>`
- **Methods**: GET
- **Description**: Retrieve a chat between two users by chat ID.

---

### Send Message

- **Endpoint**: `/api/chat/<chat_id>/messages`
- **Methods**: POST
- **Description**: Send a message from the sender to the receiver within a chat.

---

### Get Messages

- **Endpoint**: `/api/chat/<chat_id>/messages`
- **Methods**: GET
- **Description**: Retrieve all messages from a chat.

---

### Get and Mark Messages as Seen

- **Endpoint**: `/api/chat/<chat_id>/<user_id>/messages/seen`
- **Methods**: GET
- **Description**: Retrieve messages from a chat and mark them as seen by the user.

---

### Edit Message

- **Endpoint**: `/api/chat/<chat_id>/message/<message_id>`
- **Methods**: PATCH
- **Description**: Edit the content of a message in a chat.

---

### Delete Message

- **Endpoint**: `/api/chat/<chat_id>/message/<message_id>`
- **Methods**: DELETE
- **Description**: Delete a message from a chat by message ID.

---

### Create Community Chat

- **Endpoint**: `/api/<sender_id>/chat/<receiver_id>/community/<community_id>`
- **Methods**: POST
- **Description**: Create a chat between two community members without a match requirement.

---

## Matching Endpoints

### Get Potential Matches

- **Endpoint**: `/api/matches/<user_id>`
- **Methods**: GET
- **Authentication**: Required
- **Description**: Get potential matches for a user.

---

### Swipe Right

- **Endpoint**: `/api/matches/<user_id>/swipe-right/<target_id>`
- **Methods**: POST
- **Authentication**: Required
- **Description**: Express interest by swiping right on another user.

---

### Swipe Left

- **Endpoint**: `/api/matches/<user_id>/swipe-left/<target_id>`
- **Methods**: POST
- **Authentication**: Required
- **Description**: Dismiss a user by swiping left.

---

### Check If Matched

- **Endpoint**: `/api/matches/<user_id>/check/<target_id>`
- **Methods**: GET
- **Authentication**: Required
- **Description**: Check if two users have matched.

---

### Get Match List

- **Endpoint**: `/api/matches/<user_id>/list`
- **Methods**: GET
- **Authentication**: Required
- **Description**: Get the list of matches for a user.

---

### Block Match

- **Endpoint**: `/api/matches/<user_id>/block/<target_id>`
- **Methods**: POST
- **Authentication**: Required
- **Description**: Block a matched user.

---

### Remove Match

- **Endpoint**: `/api/matches/<user_id>/remove/<target_id>`
- **Methods**: DELETE
- **Authentication**: Required
- **Description**: Remove a match.

---

## User Endpoints

### Register User

- **Endpoint**: `/api/users/register`
- **Methods**: POST
- **Description**: Register a new user.

---

### Login User

- **Endpoint**: `/api/users/login`
- **Methods**: POST
- **Description**: Authenticate a user and provide a JWT token.

---

### Update Minimum Tags Required

- **Endpoint**: `/api/users/<user_id>/min-tags`
- **Methods**: PUT
- **Authentication**: Required
- **Description**: Update the user's minimum tags required for matching.

---

### Update User

- **Endpoint**: `/api/users/<user_id>`
- **Methods**: PUT
- **Authentication**: Required
- **Description**: Update user profile information.

---

### Change Password

- **Endpoint**: `/api/users/change-password`
- **Methods**: POST
- **Description**: Change the password for a user.

---

### Delete User

- **Endpoint**: `/api/users/<user_id>`
- **Methods**: DELETE
- **Authentication**: Required
- **Description**: Delete a user account.

---

### Find Users Within Radius

- **Endpoint**: `/api/users/<user_id>/radius`
- **Methods**: GET
- **Description**: Find users that are within the radius of the specified user.

---

## GeoService Endpoints

### Get Location by Country and Zip Code

- **Endpoint**: `/api/geo/location`
- **Methods**: GET
- **Description**: Fetch locations based on country and/or postal code.
- **Query Parameters**:
  - `country`: Country code (ISO 3166-1 alpha-2).
  - `postal_code`: Postal code.

---

### Get Coordinates by Country and Zip Code

- **Endpoint**: `/api/geo/coordinates`
- **Methods**: GET
- **Description**: Fetch the coordinates (latitude and longitude) based on the country and postal code.
- **Query Parameters**:
  - `country`: Country code (ISO 3166-1 alpha-2).
  - `postal_code`: Postal code.

---
