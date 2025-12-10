---
description: Frontend development guidelines for the Qualifier website
inclusion: always
---

# Frontend Development Guidelines

## Technology Stack

- **Framework**: Vanilla JavaScript (no frameworks)
- **Styling**: CSS3 with custom properties
- **Build**: No build process - direct HTML/CSS/JS
- **Compatibility**: ES5 compatible for broad browser support
- **Hosting**: AWS S3 Static Website + CloudFront CDN

## Project Structure

```
www/
├── index.html                  # Homepage/Landing page
├── wizard.html                 # Multi-step application form
├── processing.html             # Processing status page
├── approval-success.html       # Success confirmation page
├── pending-review.html         # Pending review status page
├── no-match.html               # Rejection page
├── about.html                  # About Us page
├── contact.html                # Contact form page
├── terms.html                  # Terms of Use
├── privacy.html                # Privacy Policy
│
├── css/
│   └── style.css               # Main styles and layout
│
├── js/
│   └── tracking.js             # Session and event tracking
│
└── assets/
    └── images/                 # Image assets
```

## Design System

### Colors
- Primary: `#00A878` (Green)
- Secondary: `#1B4965` (Navy Blue)
- Accent: `#FFB703` (Gold)
- Success: `#06D6A0`
- Error: `#EF476F`
- Background: `#124733` (Dark Green)
- Light Background: `#ECF9DE` (Light Green)

### Typography
- Font Family: System fonts (-apple-system, Segoe UI, Roboto, etc.)
- Base Font Size: 16px
- Headings: 700 weight
- Body: 400 weight

### Spacing
- Based on 0.5rem increments (8px base)
- Container max-width: 1200px
- Grid gap: 24px standard

### Border Radius
- Cards: 12px
- Buttons: 8px
- Input fields: 6px

## CSS Guidelines

### Organization
- Use CSS custom properties (variables) defined in `:root`
- BEM-like naming convention for classes
- Mobile-first media queries
- Separate logical sections with comments

### Example Structure
```css
:root {
  --primary-color: #00A878;
  --secondary-color: #1B4965;
  --spacing-unit: 0.5rem;
  --border-radius: 12px;
}

/* Base styles */
body { /* ... */ }

/* Layout components */
.container { /* ... */ }
.grid { /* ... */ }

/* UI components */
.btn { /* ... */ }
.card { /* ... */ }

/* Page-specific styles */
.hero { /* ... */ }
.wizard { /* ... */ }

/* Responsive styles */
@media (max-width: 768px) {
  /* Mobile styles */
}
```

### Responsive Breakpoints
- Mobile: < 768px
- Tablet: 768px - 1024px
- Desktop: > 1024px

## JavaScript Guidelines

### Code Style
- Use IIFE pattern to avoid global scope pollution
- Event delegation where appropriate
- Vanilla JS (no frameworks or libraries)
- ES5 compatible syntax for broad support

### Session Management
```javascript
// Generate UUID v4 session ID
function generateSessionId() {
  return 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g, function(c) {
    var r = Math.random() * 16 | 0;
    var v = c == 'x' ? r : (r & 0x3 | 0x8);
    return v.toString(16);
  });
}

// Store in localStorage
function getOrCreateSessionId() {
  var sessionId = localStorage.getItem('qualifier_session_id');
  if (!sessionId) {
    sessionId = generateSessionId();
    localStorage.setItem('qualifier_session_id', sessionId);
  }
  return sessionId;
}
```

### Event Tracking
```javascript
// Track events
function trackEvent(eventType, eventData) {
  var sessionId = getOrCreateSessionId();
  var payload = {
    session_id: sessionId,
    event_type: eventType,
    timestamp: new Date().toISOString(),
    event_data: eventData || {}
  };
  
  // Send to API
  fetch('/api/events', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify(payload)
  });
}
```

## Form Handling

### Wizard Form Pattern
```javascript
var WizardForm = {
  currentStep: 1,
  totalSteps: 4,
  formData: {},
  
  init: function() {
    this.bindEvents();
    this.showStep(1);
  },
  
  bindEvents: function() {
    document.addEventListener('click', function(e) {
      if (e.target.classList.contains('btn-next')) {
        WizardForm.nextStep();
      }
      if (e.target.classList.contains('btn-prev')) {
        WizardForm.prevStep();
      }
    });
  },
  
  nextStep: function() {
    if (this.validateStep(this.currentStep)) {
      this.saveStepData();
      if (this.currentStep < this.totalSteps) {
        this.currentStep++;
        this.showStep(this.currentStep);
      } else {
        this.submitForm();
      }
    }
  },
  
  saveStepData: function() {
    var stepData = this.getStepData(this.currentStep);
    
    fetch('/api/wizard/step', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        session_id: getOrCreateSessionId(),
        step_number: this.currentStep,
        step_data: stepData,
        timestamp: new Date().toISOString()
      })
    });
  }
};
```

### Form Validation
```javascript
function validateEmail(email) {
  var re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return re.test(email);
}

function validatePhone(phone) {
  var re = /^\(?([0-9]{3})\)?[-. ]?([0-9]{3})[-. ]?([0-9]{4})$/;
  return re.test(phone);
}

function validateRequired(value) {
  return value && value.trim().length > 0;
}
```

## File Upload Handling

### File Upload Component
```javascript
var FileUpload = {
  maxFileSize: 10 * 1024 * 1024, // 10MB
  allowedTypes: ['application/pdf', 'image/jpeg', 'image/png'],
  
  init: function() {
    this.bindEvents();
  },
  
  bindEvents: function() {
    var fileInput = document.getElementById('file-upload');
    if (fileInput) {
      fileInput.addEventListener('change', this.handleFileSelect.bind(this));
    }
  },
  
  handleFileSelect: function(event) {
    var files = event.target.files;
    for (var i = 0; i < files.length; i++) {
      if (this.validateFile(files[i])) {
        this.uploadFile(files[i]);
      }
    }
  },
  
  validateFile: function(file) {
    if (file.size > this.maxFileSize) {
      alert('File too large. Maximum size is 10MB.');
      return false;
    }
    
    if (this.allowedTypes.indexOf(file.type) === -1) {
      alert('Invalid file type. Please upload PDF, JPG, or PNG files.');
      return false;
    }
    
    return true;
  },
  
  uploadFile: function(file) {
    var formData = new FormData();
    formData.append('file', file);
    formData.append('session_id', getOrCreateSessionId());
    
    fetch('/api/wizard/upload', {
      method: 'POST',
      body: formData
    })
    .then(response => response.json())
    .then(data => {
      console.log('File uploaded:', data);
    })
    .catch(error => {
      console.error('Upload error:', error);
    });
  }
};
```

## Performance Guidelines

### Image Optimization
- Compress all images using TinyPNG or similar
- Use appropriate JPG quality (85-90%)
- Consider WebP format with JPG fallback
- Implement lazy loading for off-screen images

### CSS Optimization
- Minimize CSS file size
- Use efficient selectors
- Avoid deep nesting
- Group related styles

### JavaScript Optimization
- Minimize DOM queries
- Use event delegation
- Debounce scroll and resize events
- Avoid memory leaks

## Accessibility Guidelines

### Semantic HTML
```html
<!-- Use proper heading hierarchy -->
<h1>Main Page Title</h1>
<h2>Section Title</h2>
<h3>Subsection Title</h3>

<!-- Use semantic elements -->
<nav>Navigation</nav>
<main>Main content</main>
<aside>Sidebar content</aside>
<footer>Footer content</footer>

<!-- Proper form labels -->
<label for="email">Email Address</label>
<input type="email" id="email" name="email" required>
```

### ARIA Attributes
```html
<!-- Button states -->
<button aria-expanded="false" aria-controls="menu">Menu</button>

<!-- Form validation -->
<input type="email" aria-describedby="email-error" aria-invalid="true">
<div id="email-error" role="alert">Please enter a valid email</div>

<!-- Loading states -->
<button aria-busy="true">Loading...</button>
```

### Keyboard Navigation
- All interactive elements must be keyboard accessible
- Provide visible focus indicators
- Implement proper tab order
- Support Escape key for closing modals/menus

### Color Contrast
- Text meets WCAG AA standards (4.5:1 ratio)
- Don't rely solely on color to convey information
- Provide alternative text for images

## Browser Support

Target browsers:
- Chrome (last 2 versions)
- Firefox (last 2 versions)
- Safari (last 2 versions)
- Edge (last 2 versions)
- Mobile browsers (iOS Safari, Chrome Mobile)

## Testing Guidelines

### Manual Testing
- Test all interactive elements
- Verify responsive behavior on different screen sizes
- Check form validation and submission
- Test with keyboard navigation
- Verify accessibility with screen readers

### Performance Testing
- Run Lighthouse audits
- Target scores: Performance 90+, Accessibility 95+
- Monitor Core Web Vitals
- Test on slow 3G connections

## Deployment

### Build Process
```bash
# No build process required - direct file deployment
# Optimize images before deployment
# Minify CSS/JS for production (optional)
```

### S3 Sync
```bash
# Sync to S3 bucket
aws s3 sync . s3://qualifier-website-${ACCOUNT_ID}/ --delete

# Set cache headers
aws s3 cp . s3://qualifier-website-${ACCOUNT_ID}/ --recursive \
  --cache-control "max-age=31536000" \
  --exclude "*.html"

aws s3 cp . s3://qualifier-website-${ACCOUNT_ID}/ --recursive \
  --cache-control "max-age=300" \
  --include "*.html"

# Invalidate CloudFront cache
aws cloudfront create-invalidation \
  --distribution-id ${DISTRIBUTION_ID} \
  --paths "/*"
```