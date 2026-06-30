# 🚀 FastAPI CRUD API

<div align="center">

![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-FF0000?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2CA5E0?style=for-the-badge&logo=docker&logoColor=white)
![Swagger](https://img.shields.io/badge/Swagger-85EA2D?style=for-the-badge&logo=swagger&logoColor=black)

</div>

---

## 📋 Table of Contents

- [✨ Features](#-features)
- [🛠️ Tech Stack](#️-tech-stack)
- [📦 Installation](#-installation)
- [🚀 Running the API](#-running-the-api)
- [📖 API Documentation](#-api-documentation)
- [📝 API Endpoints](#-api-endpoints)
- [💻 Usage Examples](#-usage-examples)
- [📁 Project Structure](#-project-structure)
- [🧪 Testing](#-testing)
- [🐳 Docker Support](#-docker-support)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)
- [📧 Contact](#-contact)

---

## ✨ Features

A **powerful and scalable** User Management REST API built with FastAPI, featuring complete CRUD operations with automatic Swagger/ReDoc documentation.

### Core Features

| Feature | Description |
|---------|-------------|
| ✅ **Create** | Register new users with validation |
| 📖 **Read** | View user profiles and lists |
| ✏️ **Update** | Update user information |
| 🗑️ **Delete** | Remove users from the system |
| 🔍 **Search** | Find users by name or email |
| 📊 **Pagination** | Handle large user lists efficiently |
| 📝 **Validation** | Automatic data validation with Pydantic |
| 📚 **Documentation** | Auto-generated Swagger UI & ReDoc |
| 🏥 **Health Check** | Monitor API status |
| 🔒 **Error Handling** | Comprehensive error responses |

### Advanced Features

- 🚀 **Async Support** - High-performance async operations
- 🗄️ **SQLAlchemy ORM** - Database management made easy
- 📦 **Modular Design** - Clean, maintainable code structure
- 🔄 **CORS Support** - Cross-origin resource sharing
- 📝 **Logging** - Comprehensive logging system
- 🐳 **Docker Ready** - Containerization support

---

## 🛠️ Tech Stack

| Technology | Purpose | Version |
|------------|---------|---------|
| **FastAPI** | Web framework | 0.104.1+ |
| **SQLAlchemy** | Database ORM | 2.0.23+ |
| **SQLite** | Development database | 3.x |
| **PostgreSQL** | Production database (optional) | 15.x |
| **Pydantic** | Data validation | 2.x |
| **Uvicorn** | ASGI server | 0.24.0+ |
| **Python** | Programming language | 3.9+ |

---

## 📦 Installation

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)
- Git (for cloning)

### Step 1: Clone the Repository

```bash
git clone https://github.com/rajdeep547/fastapi-crud-api.git
cd fastapi-crud-api
