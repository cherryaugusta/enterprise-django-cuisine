# Enterprise Django Application – Sample Project

## Overview

This repository cuisinenstrates an enterprise-grade Django architecture implementing a production-aware configuration strategy and a fully structured application module (`cuisine`).

The goal of this project is to showcase advanced Django development, ORM mastery, clean architecture, Git discipline, and professional repository organization.

---

## Architecture Highlights

- Environment-based settings (base, development, production)
- ORM modeling with indexing
- SEO-friendly date-based URLs
- Admin interface customization
- Media handling configuration
- Namespaced URL routing
- Test-driven structure
- Clean repository organization
- Production-aware configuration patterns

---

## Application: Cuisine

A blog-style publishing system for food-related content featuring:

- Author ownership via ForeignKey
- Draft and publish workflow
- Indexed queries for performance
- Slug-based SEO routing
- Date hierarchy navigation
- Admin auto-slug generation
- Queryset filtering for published content
- Unit tests for model validation

---

## Installation (Windows)

```
git clone https://github.com/cherryaugusta/enterprise-django-cuisine.git
cd enterprise-django-cuisine
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Access:
```
http://127.0.0.1:8000/
http://127.0.0.1:8000/admin/
```
---

## Cuisinenstrated Technical Competencies
•	Django ORM deep knowledge
•	Model indexing & query optimization
•	Reverse relationships
•	Admin customization
•	Clean URL architecture
•	Media configuration
•	Environment separation
•	Git version control discipline
•	Structured commit strategy
•	Production-aware design patterns

---

## Testing
```
python manage.py test
```

---

## Disclaimer
This project is developed strictly for educational purposes and professional portfolio cuisinenstration.
It is not intended for commercial production deployment without additional security hardening, environment configuration, performance tuning, and infrastructure provisioning.

---

## License
MIT License

---
