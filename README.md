# FeedSite - Django Social Feed

A modern Django website with a beautiful home feed page featuring posts from users.

## Features

- 🎨 Modern, responsive UI with gradient backgrounds and smooth animations
- 📱 Mobile-friendly design
- 👥 User profiles with avatars
- 📝 Rich post content with images
- ⏰ Time-since-posted display
- ❤️ Like functionality
- 📄 Pagination for better performance
- 🔧 Admin interface for content management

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
   - Admin Panel: http://127.0.0.1:8000/admin/

## Admin Access

- **Username:** admin
- **Password:** admin123

## Project Structure

```
feedsite/
├── feed/                 # Main app
│   ├── models.py        # Post model
│   ├── views.py         # Feed views
│   ├── templates/       # HTML templates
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