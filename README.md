# Recipe Box API

A RESTful Recipe Management API built using Django and Django REST Framework (DRF). The application allows users to create, retrieve, update, and delete recipes through REST API endpoints.

The project demonstrates backend development, database management, API serialization, URL routing, and CRUD operations using Django REST Framework's ModelViewSet.

## Features

- Create new recipes
- Retrieve all available recipes
- Retrieve individual recipes by ID
- Update existing recipes
- Partially update recipe details
- Delete recipes
- Automatic URL routing using DefaultRouter
- JSON-based API responses
- Django REST Framework browsable API
- Preloaded sample recipes using database migrations
- SQLite database integration

## Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming language |
| Django | Backend framework |
| Django REST Framework | REST API development |
| SQLite | Database |
| Postman | API testing |
| Git & GitHub | Version control |

## Project Structure

```text
Recipe-Box-API/
│
├── recipe_box_system/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── recipes/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── manage.py
├── requirements.txt
├── app.http
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Yamuna052005/Recipe-Box-API.git
cd Recipe-Box-API
```

### 2. Create a virtual environment

```bash
python -m venv env
```

### 3. Activate the virtual environment

Windows:

```bash
env\Scripts\activate
```

Linux or macOS:

```bash
source env/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Run the development server

```bash
python manage.py runserver 3000
```

### 7. Access the API

Open the following URL in your browser:

http://127.0.0.1:3000/api/recipes/

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/recipes/` | Retrieve all recipes |
| GET | `/api/recipes/{id}/` | Retrieve a specific recipe |
| POST | `/api/recipes/` | Create a new recipe |
| PUT | `/api/recipes/{id}/` | Update an entire recipe |
| PATCH | `/api/recipes/{id}/` | Partially update a recipe |
| DELETE | `/api/recipes/{id}/` | Delete a recipe |

## Recipe Data Model

| Field | Description |
|-------|-------------|
| id | Unique recipe identifier |
| title | Name of the recipe |
| cuisine | Type of cuisine |
| prep_time_minutes | Preparation time in minutes |
| servings | Number of servings |

## API Usage Examples

### Create a Recipe

**Method:** POST

**Endpoint:**

```text
/api/recipes/
```

**Request Body:**

```json
{
    "title": "Paneer Butter Masala",
    "cuisine": "Indian",
    "prep_time_minutes": 35,
    "servings": 4
}
```

**Expected Response:** `201 Created`

### Retrieve All Recipes

**Method:** GET

```text
/api/recipes/
```

**Expected Response:** `200 OK`

### Retrieve a Specific Recipe

**Method:** GET

```text
/api/recipes/1/
```

**Expected Response:** `200 OK`

### Update a Recipe

**Method:** PUT

```text
/api/recipes/1/
```

**Request Body:**

```json
{
    "title": "Margherita Pizza",
    "cuisine": "Italian",
    "prep_time_minutes": 40,
    "servings": 5
}
```

**Expected Response:** `200 OK`

### Partially Update a Recipe

**Method:** PATCH

```text
/api/recipes/1/
```

**Request Body:**

```json
{
    "servings": 6
}
```

**Expected Response:** `200 OK`

### Delete a Recipe

**Method:** DELETE

```text
/api/recipes/1/
```

**Expected Response:** `204 No Content`

## Application Architecture

```text
Client / Postman / Browser
            |
            v
      Django URL Router
            |
            v
      Recipe ViewSet
            |
            v
      Recipe Serializer
            |
            v
       Django ORM
            |
            v
      SQLite Database
```

## Key Concepts Implemented

- RESTful API architecture
- Django Models and ORM
- ModelSerializer
- ModelViewSet
- DefaultRouter
- CRUD operations
- HTTP request methods
- HTTP status codes
- Database migrations
- JSON serialization and deserialization
- Modular backend architecture

## API Testing

The API can be tested using:

- Postman
- Django REST Framework Browsable API
- VS Code REST Client using the `app.http` file

For POST, PUT, and PATCH requests in Postman, select:

```text
Body → raw → JSON
```

Set the request header:

```text
Content-Type: application/json
```

## Future Enhancements

- JWT-based authentication
- Role-based access control
- Recipe search and filtering
- Recipe categories
- Ingredients and cooking instructions
- Recipe image uploads
- Pagination
- Swagger API documentation
- Automated API test cases
- PostgreSQL database integration
- Cloud deployment
- React frontend integration

## Learning Outcomes

Through this project, I gained practical experience in building
RESTful APIs using Django REST Framework, implementing CRUD
operations, managing database migrations, handling HTTP requests,
and organizing backend applications using a modular architecture.

## Author

**Palepogu Yamuna**

Computer Science Graduate | Python & MERN Stack Developer

- [GitHub](https://github.com/Yamuna052005)
- [LinkedIn](https://www.linkedin.com/in/palepogu-yamuna-61945430b/)
- [Portfolio](https://palepogu-yamuna-portfolio.vercel.app/)

---

If you find this project useful, consider giving the repository a star.
