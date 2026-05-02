#  Django CRUD Blog App

A simple and beginner-friendly **CRUD Application** built using the **Django Framework** and **Django Generic Class-Based Views (CBVs)**.

This project demonstrates how Django handles:

* Database operations
* Generic Views
* Template rendering
* Form handling
* URL routing
* CRUD operations

The goal of this project is to help beginners understand how a real Django application works in a clean and reusable way.

---

#  What is CRUD?

CRUD stands for:

| Operation | Meaning            | Real-Life Example            |
| --------- | ------------------ | ---------------------------- |
| Create    | Add new data       | Uploading an Instagram post  |
| Read      | View data          | Viewing posts on feed        |
| Update    | Edit existing data | Editing an Instagram caption |
| Delete    | Remove data        | Deleting a post              |

This project works exactly like that.

Users can:

* Create  posts
* Read  posts
* Update  posts
* Delete  posts

---

#  Features

1, Create New Posts
2. View All Posts
3. View Single Post Details
4. Edit Existing Posts
5. Delete Posts
6. Django Generic Class-Based Views
7. Bootstrap 5 Styling
8. Reusable Templates


---

#  Technologies Used

* Python
* Django
* HTML
* Bootstrap 5
* SQLite

---

#  Project Structure

```text
project/
│
├── models.py
├── views.py
├── urls.py
├── templates/
│   ├── base.html
│   ├── post_list.html
│   ├── post_detail.html
│   ├── post_form.html
│   └── post_confirm_delete.html
```

---

#  How This Project Works

## 1. User Opens Homepage

Django uses:

```python
ListView
```

to fetch all posts from the database and display them.

Real-life example:
Like the YouTube homepage displaying all videos.

---

## 2. User Clicks a Post

Django uses:

```python
DetailView
```

to display one specific post.

Real-life example:
Like opening a YouTube video page.

---

## 3. User Creates a New Post

Django uses:

```python
CreateView
```

to generate a form automatically and save data into the database.

Real-life example:
Posting on insta.

---

## 4. User Edits a Post

Django uses:

```python
UpdateView
```

to load existing data into a form so the user can modify it.

Real-life example:
Editing an Instagram caption.

---

## 5. User Deletes a Post

Django uses:

```python
DeleteView
```

to remove the post after confirmation.

Real-life example:
Deleting a file from Google Drive.

---

#  Models Explanation

## Post Model

```python
class Post(models.Model):
```

The `Post` model acts as the blueprint of the database table.

It stores:

* Post title
* Post content

### Title Field

```python
title=models.CharField(max_length=200)
```

Stores short text like:

```text
My First post
```

### Content Field

```python
content=models.TextField()
```

Stores long blog content.

---

## **str** Method

```python
def __str__(self):
    return self.title
```

This tells Django how the object should appear.

Without this method Django would show:

```text
Post object (1)
```

With this method Django shows:

```text
My First post
```

---

## get_absolute_url

```python
def get_absolute_url(self):
    return reverse("post_detail", args=[str(self.id)])
```

After creating or updating a post, Django automatically redirects the user to that post’s detail page.

Example:

```text
/post/1/
```

---

#  Views Explanation

Django Generic Views reduce repetitive code.

Instead of manually writing:

* database queries
* form handling
* validations
* redirects

Django already provides built-in functionality.

You only specify:

* model
* template
* fields

and Django handles the rest automatically.

---

## PostListView

```python
class PostListView(ListView):
```

Displays all posts from the database.

---

## PostDetailView

```python
class PostDetailView(DetailView):
```

Displays one specific post.

---

## PostCreateView

```python
class PostCreateView(CreateView):
```

Creates new posts using automatic Django forms.

---

## PostUpdateView

```python
class PostUpdateView(UpdateView):
```

Updates existing posts.

---

## PostDeleteView

```python
class PostDeleteView(DeleteView):
```

Deletes posts after confirmation.

---

# Templates Explanation

Templates are the frontend pages users interact with.

## base.html

Acts as the parent template containing:

* Navbar
* Bootstrap setup
* Shared layout

Other templates inherit from it using:

```django
{% extends "base.html" %}
```

---

## post_list.html

Displays all blog posts using:

```django
{% for post in posts %}
```

---

## post_detail.html

Displays:

* Post title
* Post content

---

## post_form.html

Used for:

* Creating posts
* Updating posts

Django automatically generates forms using:

```django
{{ form.as_p }}
```

---

## post_confirm_delete.html

Displays delete confirmation page.

---

#  Installation Guide

## 1. Clone Repository

```bash
https://github.com/abyshk-np/Django-CRUD-class-based-view.git
```

---

## 2. Move Into Project Folder

```bash
cd CLASSCRUD
```

---

## 3. Create Virtual Environment

```bash
python -m venv env
```

---

## 4. Activate Virtual Environment

### Windows

```bash
env\Scripts\activate
```

### Linux/Mac

```bash
source env/bin/activate
```

---

## 5. Install Django

```bash
pip install django
```

---

## 6. Run Migrations

```bash
python manage.py migrate
```

---

## 7. Start Development Server

```bash
python manage.py runserver
```

---

#  Learning Outcomes

This project helps beginners understand:

* Django Models
* Django Generic Views
* CRUD Operations
* URL Routing
* Template Inheritance
* Form Handling
* Bootstrap Integration
* Database Operations

---

# Screenshots



![Home](https://github.com/abyshk-np/Django-CRUD-class-based-view/blob/main/image/Screenshot%202026-05-01%20234110.png)
![Home](https://github.com/abyshk-np/Django-CRUD-class-based-view/blob/main/image/Screenshot%202026-05-01%20234120.png)
![Home](https://github.com/abyshk-np/Django-CRUD-class-based-view/blob/main/image/Screenshot%202026-05-01%20234129.png)
![Home](https://github.com/abyshk-np/Django-CRUD-class-based-view/blob/main/image/Screenshot%202026-05-01%20234139.png)
![Home](https://github.com/abyshk-np/Django-CRUD-class-based-view/blob/main/image/Screenshot%202026-05-01%20234147.png)


---


