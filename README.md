## Recipe Box API

Given a Django project named `recipe_box_system` with a `recipes` app that already includes a `Recipe` model, its migration, 8 seeded rows, and a working RecipeSerializer, your task is to expose full CRUD using a single ModelViewSet wired up with a DRF router, instead of separate generic views and hand-written URL patterns.

Your solution must meet the following requirements:

---

### What You Start With

- A `Recipe` model, its migration, and 8 seeded rows already exist in `recipes/models.py`.
- A `RecipeSerializer` (ModelSerializer, exposing all fields) already exists in `recipes/serializers.py`.
- The `recipes` app is already registered in `INSTALLED_APPS`, with rest\_framework already configured.

<MultiLineNote>
- Do not modify the Recipe model, its migration, or RecipeSerializer.
</MultiLineNote>

---

### Model Fields (for reference)

| Field | Type | Constraints |
|---|---|---|
| title | CharField | max\_length=150 |
| cuisine | CharField | max\_length=50 |
| prep\_time\_minutes | IntegerField | — |
| servings | IntegerField | — |

---

### ViewSet

Define a single class named `RecipeViewSet` in `recipes/views.py`, subclassing DRF's ModelViewSet, providing full CRUD for Recipe.

<MultiLineNote>
- Do not write separate list/create/detail view classes — one ModelViewSet must handle all five actions (list, create, retrieve, update, destroy).
- Do not write manual method-level logic — rely on ModelViewSet's built-in behavior, supplying only what it needs to operate.
</MultiLineNote>

---

### URL Configuration

#### recipes/urls.py

Register RecipeViewSet with a DRF router under the prefix recipes, using basename recipe, and expose the router's generated URLs.

<MultiLineNote>
- Do not write manual path() entries for list/create/detail — the URLs must come from the router.
</MultiLineNote>

#### recipe_box_system/urls.py

| URL | Includes |
|-----|-----|
| api/ | recipes.urls |

---

### API Endpoints

#### Recipe List / Create
**path**: /api/recipes/
**method**: GET, POST
**response**:

- **status**: 200 (GET)
- **content**: A JSON array of all existing recipes, including the seeded rows.
- **status**: 201 (POST, valid)
- **content**: The newly created recipe as JSON; a matching Recipe row must exist afterward.
- **status**: 400 (POST, invalid)

---

#### Recipe Detail / Update / Delete
**path**: /api/recipes/\<int:pk\>/
**method**: GET, PATCH, DELETE
**response**:

- **status**: 200 (GET)
- **content**: The requested recipe as JSON.
- **status**: 404 (GET, if pk does not exist)
- **status**: 200 (PATCH, valid)
- **content**: The updated recipe as JSON; the existing row must reflect the new values, with no duplicate row created.
- **status**: 204 (DELETE)
- **content**: The Recipe row must no longer exist afterward.

---

### Summary

| Task | Requirement |
|---|---|
| Build ViewSet | RecipeViewSet (ModelViewSet) provides full CRUD in a single class. |
| Wire Router | recipes/urls.py generates all routes via a DRF router, no manual path() entries. |
| Include URLs | /api/recipes/ and /api/recipes/\<pk\>/ are correctly routed. |

### Setup Commands

```bash
python3 -m venv env
source env/bin/activate
pip3 install -r requirements.txt
python3 manage.py migrate
python3 manage.py runserver
```

<MultiLineWarning>
- Use only `python3 -m venv env` to create the virtual environment.
- The virtual environment must be named `env`, otherwise you will get a `Submission size exceeded` error.
</MultiLineWarning>
