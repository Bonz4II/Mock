# Tommy Hilfiger × Lyst: Style Rules New Prep Campaign Landing Page

A modern, high-impact landing page for the Tommy Hilfiger "Style Rules: New Prep" campaign, designed with a focus on luxury fashion, editorial aesthetics, and conversion optimization.

## 🎨 Design Features

### Visual Design
- **Cinematic Hero Section**: Full-screen campaign imagery with parallax effects
- **Tommy Hilfiger Brand Colors**: Navy (#0f1b3c), Red (#c8102e), White, and Cream
- **Editorial Typography**: Playfair Display for headings, Inter for body text
- **Premium UI Elements**: Smooth animations, hover effects, and modern interactions

### User Experience
- **Mobile-First Design**: Optimized for all screen sizes with responsive breakpoints
- **Smooth Scrolling**: Enhanced navigation with scroll-triggered animations
- **Interactive Elements**: Product carousel, lookbook hover effects, newsletter signup
- **Accessibility**: WCAG compliant with keyboard navigation and screen reader support

## 🏗️ Structure

### Sections
1. **Navigation Bar**: Sticky header with search, wishlist, and profile icons
2. **Hero Section**: Campaign showcase with call-to-action buttons
3. **Brand Story**: Two-column layout highlighting the Racing Club concept
4. **Product Highlights**: Horizontal scrolling carousel of key pieces
5. **Lookbook**: Grid layout with hover overlays showing outfit details
6. **Newsletter CTA**: Email signup with Racing Club membership theme
7. **Footer**: Links and social media integration

### Key Components
- Responsive navigation with scroll effects
- Parallax hero background
- Touch-enabled product carousel
- Interactive lookbook with outfit tags
- Form validation for newsletter signup
- Smooth scroll animations throughout

## 🚀 Technologies Used

- **HTML5**: Semantic markup with accessibility attributes
- **CSS3**: Custom properties, Grid, Flexbox, animations
- **Vanilla JavaScript**: Modern ES6+ features, no dependencies
- **Google Fonts**: Playfair Display and Inter font families

## 📱 Responsive Breakpoints

- **Desktop**: 1200px+ (Full layout with all features)
- **Tablet**: 768px - 1199px (Adjusted grid layouts)
- **Mobile**: 320px - 767px (Stacked layouts, touch-optimized)

## 🎯 Performance Features

- **Optimized Loading**: Critical CSS inlined, fonts preloaded
- **Smooth Animations**: Hardware-accelerated transforms
- **Touch Support**: Swipe gestures for carousel navigation
- **Lazy Loading**: Ready for image optimization when assets are added
- **Throttled Scroll**: Performance-optimized scroll event handling

## 🔧 Setup & Usage

1. **Clone or Download** the project files
2. **Open `index.html`** in a modern web browser
3. **No build process required** - pure HTML, CSS, and JavaScript

### File Structure
```
/
├── index.html          # Main HTML structure
├── styles.css          # Complete CSS styling
├── script.js           # Interactive functionality
└── README.md           # Project documentation
```

## 🎨 Customization

### Colors
The Tommy Hilfiger color palette is defined in CSS custom properties:
```css
:root {
    --th-navy: #0f1b3c;
    --th-red: #c8102e;
    --th-white: #ffffff;
    --th-cream: #f8f6f0;
}
```

### Typography
```css
--font-display: 'Playfair Display', serif;
--font-body: 'Inter', sans-serif;
```

### Animations
All animations respect `prefers-reduced-motion` for accessibility.

## 📸 Adding Real Images

Replace the placeholder backgrounds in CSS:
```css
.hero-image {
    background-image: url('path/to/campaign-hero.jpg');
}
```

Update product and lookbook images by replacing the placeholder classes with actual image elements.

## 🔍 SEO & Accessibility

- **Semantic HTML**: Proper heading hierarchy and landmark elements
- **Alt Text**: Ready for image descriptions
- **Focus Management**: Keyboard navigation support
- **Screen Readers**: ARIA labels and descriptions
- **Meta Tags**: SEO-optimized title and description

## 🚀 Deployment

This is a static website that can be deployed to:
- **GitHub Pages**
- **Netlify**
- **Vercel**
- **Any static hosting service**

Simply upload the files to your hosting provider.

## 🎯 Campaign Goals

- **Brand Awareness**: Showcase Tommy Hilfiger Racing Club aesthetic
- **Product Discovery**: Highlight key collection pieces
- **Email Capture**: Build Racing Club membership list
- **Engagement**: Interactive lookbook and product exploration

## 📊 Analytics Ready

The JavaScript includes event tracking functions ready for:
- Google Analytics
- Facebook Pixel
- Custom analytics solutions

## 🔧 Browser Support

- **Modern Browsers**: Chrome 60+, Firefox 60+, Safari 12+, Edge 79+
- **Mobile Browsers**: iOS Safari 12+, Chrome Mobile 60+
- **Graceful Degradation**: Core functionality works in older browsers

## 📝 License

This project is created for demonstration purposes. Tommy Hilfiger and Lyst are registered trademarks of their respective owners.

---

**Created with ❤️ for the Tommy Hilfiger Racing Club campaign**