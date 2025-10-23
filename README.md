# FeedSite - Django Social Feed

A modern Django website with a beautiful home feed page featuring posts from users.

## Features

- 🎨 Modern, responsive UI with gradient backgrounds and smooth animations
- 📱 Mobile-friendly design with responsive navigation
- 👥 User profiles with avatars and clickable author links
- 📝 Rich post content with images
- ⏰ Time-since-posted display
- ❤️ Interactive AJAX like functionality with loading animations
- ✨ Post creation form with validation
- 🔗 User profile pages showing individual user posts
- 📄 Pagination for better performance
- 🔧 Admin interface for content management
- 🎯 Fixed navigation bar with smooth transitions
- 💫 Toast notifications for user feedback
- 🎭 Beautiful hover effects and animations

## Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

3. **Visit the website:**
   - Home Feed: http://127.0.0.1:8000/
   - Create Post: http://127.0.0.1:8000/create/
   - Admin Panel: http://127.0.0.1:8000/admin/

## Admin Access

- **Username:** admin
- **Password:** admin123

## Project Structure

```
feedsite/
├── feed/                 # Main app
│   ├── models.py        # Post model with time utilities
│   ├── views.py         # Feed views, post creation, user profiles
│   ├── forms.py         # Django forms for post creation
│   ├── urls.py          # URL routing
│   ├── templates/       # HTML templates
│   │   ├── base.html    # Base template with navigation
│   │   ├── home.html    # Home feed template
│   │   ├── create_post.html # Post creation form
│   │   └── user_profile.html # User profile page
│   └── admin.py         # Admin configuration
├── feedsite/            # Project settings
├── manage.py            # Django management
└── requirements.txt     # Dependencies
```

## Sample Data

The project comes with sample posts and users to demonstrate the feed functionality. You can add more content through the admin panel or create additional posts programmatically.

## Customization

- **Styling:** Modify the CSS in `feed/templates/feed/base.html`
- **Models:** Add fields to the Post model in `feed/models.py`
- **Views:** Customize the feed logic in `feed/views.py`
- **Templates:** Update the HTML templates in `feed/templates/`

## Technologies Used

- Django 5.2.7
- SQLite (default database)
- HTML5 & CSS3
- Responsive design principles