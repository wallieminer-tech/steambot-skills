---
name: api-docs-generator
description: Auto-generate beautiful API documentation from OpenAPI/Swagger specs. Interactive examples, code snippets, and API playground.
metadata:
  clawdbot:
    emoji: 📖
    os: [linux, darwin, win32]
    category: webdev
    price: 30
    tags: [api, documentation, openapi, swagger, rest]
  openclaw:
    requires: [python3, jinja2]
    version: 1.0.0
---

# API Documentation Generator

Beautiful API docs from OpenAPI specs. Zero manual work.

## Features

- 📖 **Auto-Generated** - From OpenAPI/Swagger specs
- 🎨 **Beautiful UI** - Clean, modern design
- 💻 **Code Examples** - Multiple languages
- 🧪 **Interactive Playground** - Test endpoints in browser
- 🔍 **Search** - Fast endpoint search
- 🔐 **Auth Support** - API keys, OAuth, JWT

## Supported Formats

| Format | Import | Export |
|--------|--------|--------|
| OpenAPI 3.0 | ✅ | ✅ |
| OpenAPI 3.1 | ✅ | ✅ |
| Swagger 2.0 | ✅ | ✅ |
| RAML | ✅ | ❌ |
| API Blueprint | ✅ | ❌ |

## Installation

```bash
# Copy to skills folder
cp -r api-docs-generator ~/.openclaw/workspace/skills/

# Run
openclaw run api-docs-generator --spec openapi.yaml
```

## Usage

### Basic Usage

```bash
# Generate docs from OpenAPI spec
openclaw run api-docs-generator --spec openapi.yaml

# Output:
# 📖 Generating API documentation...
# 
# Parsing: openapi.yaml
# Found: 25 endpoints
# - GET /users
# - POST /users
# - GET /users/{id}
# - PUT /users/{id}
# - DELETE /users/{id}
# 
# Generating:
# - index.html
# - endpoints.html
# - models.html
# - playground.html
# - style.css
# - script.js
# 
# ✅ Documentation generated!
# 📁 Output: docs/
```

### With Custom Theme

```bash
openclaw run api-docs-generator \
    --spec openapi.yaml \
    --theme dark \
    --title "My API Docs"
```

### With Interactive Playground

```bash
openclaw run api-docs-generator \
    --spec openapi.yaml \
    --playground \
    --base-url https://api.example.com
```

## OpenAPI Spec Example

```yaml
openapi: 3.0.0
info:
  title: My API
  version: 1.0.0
  description: A sample API documentation

servers:
  - url: https://api.example.com/v1

paths:
  /users:
    get:
      summary: List all users
      tags:
        - Users
      responses:
        '200':
          description: A list of users
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '#/components/schemas/User'
    
    post:
      summary: Create a user
      tags:
        - Users
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/User'
      responses:
        '201':
          description: User created

components:
  schemas:
    User:
      type: object
      properties:
        id:
          type: integer
        name:
          type: string
        email:
          type: string
```

## Generated Documentation

### Endpoint Page

```
GET /users
List all users

Parameters:
- page (query, integer): Page number
- limit (query, integer): Items per page

Response:
{
  "data": [
    {
      "id": 1,
      "name": "John Doe",
      "email": "john@example.com"
    }
  ],
  "total": 100,
  "page": 1
}

Code Examples:
- cURL
- Python
- JavaScript
- Go
- Ruby
```

## Configuration

Edit `config.json`:

```json
{
  "spec_file": "openapi.yaml",
  "title": "My API Documentation",
  "description": "API documentation for developers",
  "version": "1.0.0",
  "theme": "light",
  "base_url": "https://api.example.com",
  "features": {
    "playground": true,
    "search": true,
    "code_examples": true,
    "authentication": true
  },
  "languages": ["curl", "python", "javascript", "go", "ruby"],
  "output_dir": "docs"
}
```

## Code Examples

The generator automatically creates code examples in multiple languages:

### cURL

```bash
curl -X GET "https://api.example.com/users" \
  -H "Authorization: Bearer YOUR_API_KEY"
```

### Python

```python
import requests

response = requests.get(
    "https://api.example.com/users",
    headers={"Authorization": "Bearer YOUR_API_KEY"}
)
print(response.json())
```

### JavaScript

```javascript
const response = await fetch('https://api.example.com/users', {
  headers: {
    'Authorization': 'Bearer YOUR_API_KEY'
  }
});
const data = await response.json();
console.log(data);
```

## Interactive Playground

```
┌─────────────────────────────────────────────────────────┐
│ API Playground                                           │
├─────────────────────────────────────────────────────────┤
│ GET /users                                              │
│                                                         │
│ Parameters:                                             │
│ ┌─────────────────────────────────────────────────┐   │
│ │ page: [1    ] limit: [10   ]                     │   │
│ └─────────────────────────────────────────────────┘   │
│                                                         │
│ Headers:                                                │
│ ┌─────────────────────────────────────────────────┐   │
│ │ Authorization: Bearer YOUR_API_KEY              │   │
│ └─────────────────────────────────────────────────┘   │
│                                                         │
│ [Send Request]                                          │
│                                                         │
│ Response:                                               │
│ ┌─────────────────────────────────────────────────┐   │
│ │ Status: 200 OK                                  │   │
│ │ {                                               │   │
│ │   "data": [...]                                 │   │
│ │ }                                               │   │
│ └─────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────┘
```

## Python API

```python
from api_docs_generator import APIDocGenerator

# Create generator
generator = APIDocGenerator(spec_file="openapi.yaml")

# Generate documentation
generator.generate(
    title="My API Docs",
    theme="dark",
    playground=True,
    languages=["curl", "python", "javascript"]
)

# Serve locally
generator.serve(port=8080)
```

## Output Structure

```
docs/
├── index.html           # Home page
├── endpoints.html       # All endpoints
├── models.html          # Data models
├── playground.html      # Interactive playground
├── auth.html            # Authentication guide
├── css/
│   └── style.css
├── js/
│   └── script.js
└── assets/
    └── logo.png
```

## Themes

| Theme | Description |
|-------|-------------|
| **light** | Clean white background |
| **dark** | Dark mode for developers |
| **minimal** | Minimal, content-focused |

## Pricing

- **Free:** 1 API, basic features
- **Pro ($30):** Unlimited APIs, playground, all languages
- **Enterprise ($100):** Custom themes, team access, priority support

---

**Beautiful docs, zero effort.** 📖