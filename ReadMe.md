## Blog Site Api
Created a RestFull api for Blog site with **Django RestFramework**.

- User should create an account  to access all features of api(registrarion)
- Login is required and it works with JWT tokens (access and refresh tokens)
- Home api will show all blogs present(created by all users).
- OwnedBlog api will show logged in users blogs only(created by you) where you can Create, Update and Delete blogs(only authors or owners are allowed to make changes).
- Comments api will show comments on a particular blog, all comments made by the logged in user and also can Create and Delete comments.

---

## Tech Used
- DRF - Django RestFramework.
- Django ORM
- Django Serializers for data validation and conversion from json to objects and vice versa.
- Django Migrations
- Various Django apps (Auth, Users, Blog, Comment).
- SimpleJWT for JWT tokens, login api adn refresh token api.

---

## Database Schema
### `Blog` Table

| Column    | Type         |
|-----------|--------------|
|    id     | int (PK)     |
|   author  | User (FK)    |
|   title   | CharField    |
|   slug    | SlugField    |
|  content  | TextField    |
| created_at| DateField    |
|    tag    | CharField    |


### `Comment` Table

| Column    | Type         |
|-----------|--------------|
|    id     | int (PK)     |
|   user    | User (FK)    |
|   blog    | Blog (FK)    |
|  content  | TextField    |
| created_at| DateField    |

---

## API Endpoints(URL's)

### `Users` Api

```bash
users/signup/
```
- HTTP Methods = ['POST']
- Through this api users can create there accounts by entering email, username, password.

```bash
users/login/
```
- HTTP Methods = ['POST']
- Users can login there accounts by entering username and password.

### `Blog` Api

```bash
blogs/home/
```
- HTTP Methods = ['GET']
- User can see all blogs created by all users.

```bash
blogs/ownedblogs/
```
- HTTP Methods = ['GET']
- User can see all blogs created by user itself.

```bash
blogs/create/
```
- HTTP Methods = ['POST']
- User can create new blogs by entering data(title, tag, content).

```bash
blogs/slug/
```
- HTTP Methods = ['GET']
- slug is nothing but a simpler representation of blogs(titles) to make them readable and understandable for users.
- User can access full blog content also comments available on that particular blog.

```bash
blogs/slug/
```
- HTTP Methods = ['PUT','PATCH']
- User can Update there existing blogs but only the authors are allowed to make changes to there blogs.

```bash
blogs/slug/
```
- HTTP Methods = ['DELETE']
- User can Delete there existing blogs here too ownership will be checked.

### `Comment` Api

```bash
comments/
```
- HTTP Methods = ['GET']
- User can see all comments he/she made on all blogs.

```bash
comments/slug/
```
- HTTP Methods = ['POST']
- User can comment on blog whose slug is in url.

```bash
comments/id/
```
- HTTP Methods = ['DELETE']
- User can delete comment by comment id in url here too ownership will be checked.

---


## Learning Path 
Crafted this project jsut to implement my learnings, I will improving this project in future by adding new techs like pagination, rate limiting or may be new features like a chat room for two users via (websockets). I will be continuing my learning path to be an API developer and an ML Engineer, all pull requests and commits are accepted pleae review project and notify me the bugs and loopholes.

### Author
Atharva Manale aka Apex Levo