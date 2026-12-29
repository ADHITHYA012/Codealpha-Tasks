# Project Report – Social Media Platform

## Introduction
The Mini Social Media Platform allows registered users to create profiles, publish posts, comment, like posts and follow other users.

## Objectives
- Provide user registration and authentication.
- Display a community feed and user profiles.
- Allow posts and comments.
- Implement like/unlike and follow/unfollow features.
- Store users and social interactions in a database.

## Requirements
**Software:** Python 3.10+, Django 5.x, SQLite, HTML5, CSS3, VS Code and a modern browser.
**Hardware:** Computer with 4 GB RAM recommended and at least 500 MB free storage.

## Modules
1. User module – registration, login and logout.
2. Profile module – user profile and follower/following counts.
3. Post module – create and display text posts.
4. Interaction module – like/unlike posts and add comments.
5. Follow module – follow and unfollow users.

## Database Design
- User: Django built-in account table.
- Profile: one-to-one relation to a user and optional bio.
- Post: author, content, timestamp and many-to-many likes.
- Comment: post, author, text and timestamp.
- Follow: follower, followed user and timestamp with unique pair constraint.

## Testing / Expected Output
- Registration creates a user account and signs the user in.
- Publishing a post adds it to the top of the feed.
- Like/unlike toggles the like state and count.
- Comments appear beneath the related post.
- Profile pages show the username, posts and follower/following counts.
- Follow/unfollow creates or removes the relationship.

## Conclusion
The project demonstrates core social networking features using Django and SQLite. Private messaging, media uploads, notifications and moderation can be added in future versions.
