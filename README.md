# Advanced Blog Platform

A full-featured blog platform built with Django, featuring user authentication, role-based permissions, and rich content management.

## Features

- User authentication (register, login, logout)
- Role-based permissions (Admin, Author, Reader)
- Rich text editor for blog posts
- Image upload support
- Categories and tags
- Comment system with moderation
- Responsive design using Bootstrap
- Search functionality
- SEO-friendly URLs

## Setup Instructions

1. Clone the repository:
```bash
git clone https://github.com/yourusername/advanced-blog.git
cd advanced-blog
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure the database:
```bash
python manage.py makemigrations
python manage.py migrate
```

5. Create a superuser:
```bash
python manage.py createsuperuser
```

6. Run the development server:
```bash
python manage.py runserver
```

The application will be available at http://127.0.0.1:8000/

## Project Structure

```
advanced_blog/
├── accounts/            # User management app
├── blog/               # Blog functionality app
├── media/              # User-uploaded files
├── static/             # Static files
├── templates/          # HTML templates
└── advanced_blog/      # Project configuration
```

## User Roles

1. Admin
   - Full access to all features
   - Can manage all posts and comments
   - Can moderate comments
   - Can manage user roles

2. Author
   - Can create, edit, and delete own posts
   - Can manage comments on own posts
   - Access to author dashboard

3. Reader
   - Can read posts
   - Can comment on posts (requires moderation)
   - Can manage own profile

## Database Schema

### Post Model
- Title (CharField)
- Slug (SlugField)
- Content (RichTextField)
- Author (ForeignKey to User)
- Category (ForeignKey to Category)
- Tags (ManyToManyField to Tag)
- Status (Draft/Published)
- Created/Updated timestamps

### Category Model
- Name
- Slug

### Tag Model
- Name
- Slug

### Comment Model
- Post (ForeignKey to Post)
- User (ForeignKey to User)
- Content
- Created timestamp
- Approved status

### Profile Model
- User (OneToOneField)
- Role (Admin/Author/Reader)
- Bio
- Avatar

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Bootstrap for the responsive design
- CKEditor for the rich text editor
- Select2 for enhanced select inputs