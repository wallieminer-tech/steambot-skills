---
name: form-builder
description: Generate HTML forms with validation, styling, and backend integration. Contact forms, surveys, registration forms, and more.
metadata:
  clawdbot:
    emoji: 📝
    os: [linux, darwin, win32]
    category: webdev
    price: 10
    tags: [forms, html, validation, contact, survey]
  openclaw:
    requires: [python3, jinja2]
    version: 1.0.0
---

# Form Builder

Generate beautiful, validated forms in minutes. No backend required.

## Features

- 📝 **Multiple Types** - Contact, survey, registration, checkout
- ✅ **Validation** - Built-in client + server validation
- 🎨 **Styling** - Modern, responsive designs
- 🔗 **Integration** - Email, webhook, database
- 📊 **Analytics** - Track submissions
- 🔐 **Security** - CSRF, honeypot, rate limiting

## Form Types

| Type | Fields | Use Case |
|------|--------|----------|
| **Contact** | Name, email, message | Customer inquiries |
| **Survey** | Multiple choice, text | Feedback collection |
| **Registration** | Name, email, password | User accounts |
| **Checkout** | Card, address, billing | Payment processing |
| **Newsletter** | Email only | Email list growth |
| **Support** | Name, email, issue | Help desk |

## Installation

```bash
# Copy to skills folder
cp -r form-builder ~/.openclaw/workspace/skills/

# Run
openclaw run form-builder --type contact --output forms/
```

## Usage

### Basic Contact Form

```bash
# Generate contact form
openclaw run form-builder --type contact

# Output:
# 📝 Generating contact form...
# 
# Fields:
# - Name (text, required)
# - Email (email, required)
# - Subject (text)
# - Message (textarea, required)
# 
# Generated:
# - contact.html (form HTML)
# - style.css (form styles)
# - validate.js (client validation)
# - process.php (backend handler)
# 
# ✅ Form created!
# 📁 Output: forms/contact/
```

### Custom Form

```bash
# Generate custom form
openclaw run form-builder --custom \
    --fields "name,email,phone,message,newsletter" \
    --style modern \
    --validation strict
```

### Survey Form

```bash
# Generate survey form
openclaw run form-builder --type survey \
    --questions 10 \
    --style minimal
```

## Generated Form

```html
<!-- contact.html -->
<form id="contact-form" class="form-container" action="/submit" method="POST">
    <!-- Honeypot (spam protection) -->
    <input type="text" name="_honey" style="display:none">
    
    <!-- CSRF Token -->
    <input type="hidden" name="_csrf" value="generated-token">
    
    <div class="form-group">
        <label for="name">Name *</label>
        <input type="text" id="name" name="name" required 
               placeholder="Your name" 
               data-validation="required|min:2|max:100">
        <span class="error-message" id="name-error"></span>
    </div>
    
    <div class="form-group">
        <label for="email">Email *</label>
        <input type="email" id="email" name="email" required 
               placeholder="your@email.com"
               data-validation="required|email">
        <span class="error-message" id="email-error"></span>
    </div>
    
    <div class="form-group">
        <label for="message">Message *</label>
        <textarea id="message" name="message" required 
                  placeholder="Your message..."
                  data-validation="required|min:10|max:1000"></textarea>
        <span class="error-message" id="message-error"></span>
    </div>
    
    <button type="submit" class="btn btn-primary">Send Message</button>
    
    <div class="form-status" id="form-status"></div>
</form>

<script src="validate.js"></script>
<link rel="stylesheet" href="style.css">
```

## Validation

### Client-Side

```javascript
// validate.js
const validators = {
    required: (value) => value.trim() !== '' || 'This field is required',
    email: (value) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value) || 'Invalid email',
    min: (value, len) => value.length >= len || `Minimum ${len} characters`,
    max: (value, len) => value.length <= len || `Maximum ${len} characters`,
    phone: (value) => /^[\d\s\-\+\(\)]+$/.test(value) || 'Invalid phone'
};

document.getElementById('contact-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    // Validate all fields
    const errors = validateForm();
    if (Object.keys(errors).length > 0) {
        showErrors(errors);
        return;
    }
    
    // Submit form
    const formData = new FormData(e.target);
    const response = await fetch('/api/contact', {
        method: 'POST',
        body: formData
    });
    
    if (response.ok) {
        showSuccess('Message sent successfully!');
    } else {
        showError('Failed to send message. Please try again.');
    }
});
```

### Server-Side (PHP)

```php
<?php
// process.php

// CSRF validation
session_start();
if (!isset($_POST['_csrf']) || $_POST['_csrf'] !== $_SESSION['csrf_token']) {
    http_response_code(403);
    exit('CSRF validation failed');
}

// Honeypot check (spam protection)
if (!empty($_POST['_honey'])) {
    http_response_code(400);
    exit('Spam detected');
}

// Rate limiting
$ip = $_SERVER['REMOTE_ADDR'];
$rate_limit_file = "/tmp/form_rate_{$ip}";
if (file_exists($rate_limit_file) && 
    time() - filemtime($rate_limit_file) < 60) {
    http_response_code(429);
    exit('Rate limit exceeded');
}
touch($rate_limit_file);

// Validation
$errors = [];

$name = trim($_POST['name'] ?? '');
if (empty($name)) $errors[] = 'Name is required';

$email = filter_var($_POST['email'] ?? '', FILTER_VALIDATE_EMAIL);
if (!$email) $errors[] = 'Valid email is required';

$message = trim($_POST['message'] ?? '');
if (strlen($message) < 10) $errors[] = 'Message must be at least 10 characters';

if (!empty($errors)) {
    http_response_code(400);
    echo json_encode(['errors' => $errors]);
    exit;
}

// Send email
$to = 'contact@example.com';
$subject = "Contact Form: {$_POST['subject'] ?? 'No Subject'}";
$body = "Name: $name\nEmail: $email\n\n$message";
mail($to, $subject, $body);

// Save to database (example)
// $db->insert('submissions', [
//     'name' => $name,
//     'email' => $email,
//     'message' => $message,
//     'created_at' => date('Y-m-d H:i:s')
// ]);

echo json_encode(['success' => true]);
```

## Styling

```css
/* style.css */
.form-container {
    max-width: 600px;
    margin: 0 auto;
    padding: 2rem;
}

.form-group {
    margin-bottom: 1.5rem;
}

.form-group label {
    display: block;
    margin-bottom: 0.5rem;
    font-weight: 600;
}

.form-group input,
.form-group textarea,
.form-group select {
    width: 100%;
    padding: 0.75rem;
    border: 2px solid #e0e0e0;
    border-radius: 0.5rem;
    font-size: 1rem;
    transition: border-color 0.2s;
}

.form-group input:focus,
.form-group textarea:focus {
    border-color: #007AFF;
    outline: none;
}

.error-message {
    color: #FF3B30;
    font-size: 0.875rem;
    margin-top: 0.5rem;
}

.btn {
    display: inline-block;
    padding: 0.75rem 1.5rem;
    background: #007AFF;
    color: white;
    border: none;
    border-radius: 0.5rem;
    font-size: 1rem;
    cursor: pointer;
    transition: background 0.2s;
}

.btn:hover {
    background: #0056b3;
}

.form-status {
    margin-top: 1rem;
    padding: 1rem;
    border-radius: 0.5rem;
}

.form-status.success {
    background: #d4edda;
    color: #155724;
}

.form-status.error {
    background: #f8d7da;
    color: #721c24;
}
```

## Configuration

Edit `config.json`:

```json
{
  "form_type": "contact",
  "fields": [
    {"name": "name", "type": "text", "required": true, "validation": "required|min:2|max:100"},
    {"name": "email", "type": "email", "required": true, "validation": "required|email"},
    {"name": "phone", "type": "tel", "required": false, "validation": "phone"},
    {"name": "message", "type": "textarea", "required": true, "validation": "required|min:10|max:1000"}
  ],
  "style": "modern",
  "theme": "light",
  "integrations": {
    "email": "contact@example.com",
    "webhook": "https://hooks.slack.com/...",
    "database": true
  },
  "security": {
    "csrf": true,
    "honeypot": true,
    "rate_limit": 60
  },
  "analytics": true
}
```

## Integration Options

| Integration | Description |
|-------------|-------------|
| **Email** | Send to email address |
| **Webhook** | POST to URL |
| **Database** | Save to MySQL/PostgreSQL |
| **Slack** | Post to Slack channel |
| **Discord** | Post to Discord channel |

## Pricing

- **Free:** Basic forms, email integration
- **Pro ($10):** All form types, webhook, database
- **Enterprise ($30):** Custom forms, API access, priority support

---

**Build forms, not headaches.** 📝