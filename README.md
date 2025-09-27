# Shopie - Your Modern Shopping Experience 🛍️

A modern, rebranded Django e-commerce platform with a fresh, vibrant design and enhanced user experience.

## ✨ Features

### 🎨 Modern Design
- **Gradient-based UI** with vibrant color schemes
- **Poppins font** for modern typography
- **Smooth animations** and hover effects
- **Card-based layouts** for better visual hierarchy
- **Responsive design** for all devices

### 🛒 E-commerce Functionality
- **Product Catalog** with search functionality
- **Shopping Cart** with cookie-based storage
- **User Authentication** (Customer & Admin)
- **Order Management** with status tracking
- **PDF Invoice Generation**
- **Admin Dashboard** with statistics
- **Customer Profiles** with image uploads
- **Feedback System**

### 🎯 User Roles
- **Customers**: Browse, shop, track orders, manage profile
- **Admins**: Manage products, customers, orders, view analytics

## 🚀 Quick Start

### Prerequisites
- Python 3.x
- Django 3.0.5
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd shopie
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Database setup**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create superuser (Admin)**
   ```bash
   python manage.py createsuperuser
   ```

5. **Run the application**
   ```bash
   python manage.py runserver
   ```

6. **Access the application**
   - Main site: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## 🎨 Design Updates

### Color Palette
- **Primary**: Gradient blues (#667eea to #764ba2)
- **Secondary**: Coral/Pink (#FF6B6B to #FF8E8E)
- **Accent**: Teal (#4ECDC4 to #44A08D)
- **Background**: Light gradients (#f5f7fa to #c3cfe2)

### Typography
- **Font Family**: Poppins (Google Fonts)
- **Weights**: 300, 400, 500, 600, 700

### UI Components
- **Rounded corners** (15-25px border-radius)
- **Soft shadows** with transparency
- **Gradient buttons** with hover animations
- **Modern form inputs** with focus effects

## 📱 Responsive Design

The application is fully responsive and works seamlessly across:
- **Desktop** (1200px+)
- **Tablet** (768px - 1199px)
- **Mobile** (< 768px)

## 🔧 Technical Stack

- **Backend**: Django 3.0.5
- **Database**: SQLite3 (development)
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Bootstrap 3.3.0 + Custom CSS
- **Icons**: Font Awesome 4.7.0
- **PDF Generation**: xhtml2pdf

## 📂 Project Structure

```
shopie/
├── ecom/                   # Main Django app
│   ├── models.py          # Database models
│   ├── views.py           # View functions
│   ├── forms.py           # Django forms
│   └── ...
├── templates/ecom/        # HTML templates
├── static/                # Static files
│   ├── css/              # Custom stylesheets
│   ├── images/           # Images and banners
│   └── ...
├── ecommerce/            # Django project settings
└── manage.py             # Django management script
```

## 🎯 Key Pages

- **Homepage**: Product showcase with modern slider
- **Product Catalog**: Grid-based product display
- **Shopping Cart**: Clean cart interface
- **Checkout**: Streamlined order process
- **User Dashboard**: Profile and order management
- **Admin Panel**: Complete admin interface

## 🔐 Security Features

- CSRF protection
- User authentication
- Role-based access control
- Secure password handling

## 🚀 Future Enhancements

- [ ] Payment gateway integration
- [ ] Advanced search and filtering
- [ ] Product reviews and ratings
- [ ] Wishlist functionality
- [ ] Email notifications
- [ ] Social media integration
- [ ] Multi-language support

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

**Shopie** - Making online shopping a delightful experience! 🎉