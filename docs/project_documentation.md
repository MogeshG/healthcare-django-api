# Healthcare Backend System - Technical Documentation

## Overview
This project provides a robust, RESTful backend for a healthcare application. It facilitates the management of patients, doctors, and the specific assignments (mappings) between them. The application is built using the **Django** framework combined with **Django REST Framework (DRF)**.

## Architecture & Technology Stack
- **Framework**: Django 6.x
- **API Toolkit**: Django REST Framework (DRF)
- **Database**: PostgreSQL (via `psycopg2`)
- **Authentication**: Stateless JSON Web Tokens (JWT) using `djangorestframework-simplejwt`
- **Documentation**: Swagger/OpenAPI generated via `drf-spectacular`

## Project Structure
The project follows a standard modular Django design:
- `healthcare_backend/`: The main Django project configuration folder containing base settings, global routes, and WSGI/ASGI entry points.
- `apps/`: A dedicated folder containing the isolated, feature-driven Django applications:
  - `authentication/`: Overrides default Django authentication to utilize an email-first paradigm.
  - `patients/`: Handles patient demographic models.
  - `doctors/`: Handles medical staff records.
  - `mappings/`: Handles the many-to-many intersection joining Patients and Doctors.

## Database Modeling

### 1. User (`apps.authentication`)
Extends `AbstractUser` to redefine authentication properties.
- **Fields**: `id`, `name`, `email` (unique identifier), `password`.
- **Constraint**: `USERNAME_FIELD = 'email'` (Bypasses default Django `username`).

### 2. Patient (`apps.patients`)
Represents an individual receiving care.
- **Fields**: `name`, `age`, `gender`, `contact_number`
- **Relations**: `created_by` (ForeignKey to `User`) to track auditing.

### 3. Doctor (`apps.doctors`)
Represents medical personnel.
- **Fields**: `name`, `specialization`, `contact_number`
- **Relations**: `created_by` (ForeignKey to `User`).

### 4. PatientDoctorMapping (`apps.mappings`)
Serves as an associative entity establishing assignments.
- **Relations**: `patient` (ForeignKey), `doctor` (ForeignKey).
- **Constraint**: `unique_together` on patient and doctor ensuring a doctor is never doubly assigned to the exact same patient.

## API Endpoints

### 1. Authentication
*Requires no authentication headers.*
- `POST /api/auth/register/`: Accepts `name`, `email`, and `password`. Creates a new User.
- `POST /api/auth/login/`: Accepts `email` and `password`. Returns `{ "access", "refresh" }` JWT tokens.

### 2. Patients
*Secured. Requires header: `Authorization: Bearer <access_token>`*
- `GET /api/patients/`: Returns all patients created exclusively by the user making the request.
- `POST /api/patients/`: Creates a patient record and automatically attaches the requesting user as `created_by`.
- `GET`, `PUT`, `DELETE /api/patients/<id>/`: Detail-level operations.

### 3. Doctors
*Secured. Requires header: `Authorization: Bearer <access_token>`*
- `GET /api/doctors/`: Returns all doctors.
- `POST /api/doctors/`: Creates a new doctor.
- `GET`, `PUT`, `DELETE /api/doctors/<id>/`: Detail-level operations.

### 4. Mappings (Assignments)
*Secured. Requires header: `Authorization: Bearer <access_token>`*
- `GET /api/mappings/`: Returns all mappings.
- `POST /api/mappings/`: Connects a patient and doctor via IDs (Requires `{ "patient": id, "doctor": id }`).
- `GET /api/mappings/<patient_id>/`: Specially crafted route to return an array of perfectly inflated **Doctor** objects assigned to the specified `<patient_id>`.
- `DELETE /api/mappings/<id>/`: Removes the unique linkage constraint using its mapping ID.

## Swagger / OpenAPI Integration
The API provides dynamically updating Swagger documentation out of the box.
- Standard UI: `GET /api/docs/`
- Raw Schema: `GET /api/schema/`
These auto-generate the body request/response specifications directly from the defined DRF serializers.

## Security & Secrets
Environment variables handle all sensitive data. Ensure a `.env` file exists at the root namespace with:
```env
ACCESS_TOKEN_LIFETIME_MINUTES=60
REFRESH_TOKEN_LIFETIME_DAYS=7
DB_NAME=healthcare_db
DB_USER=postgres
DB_PASSWORD=123456
DB_HOST=localhost
DB_PORT=5432
```
Using `python-dotenv`, `settings.py` safely intercepts these without exposing them in Version Control systems.

## Installation & Setup

1. **Clone the repository and enter the directory**:
   ```bash
   git clone <repository_url>
   cd <project_directory>
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   Create a `.env` file referencing the structure above and configure your PostgreSQL database.

5. **Apply database migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

## Running the Application

1. **Start the local development server**:
   ```bash
   python manage.py runserver
   ```

2. **Access the API**:
   The backend logic will be available by default at `http://localhost:8000/api/`.

3. **Explore documentation**:
   Navigate to `http://localhost:8000/api/docs/` for the Swagger UI interface.
