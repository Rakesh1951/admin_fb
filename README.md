# College Admin Dashboard System

A comprehensive full-stack web application for college administration built with React.js + Tailwind CSS (frontend) and FastAPI + PostgreSQL (backend).

## 🚀 Features

### Admin Authentication
- JWT-based secure authentication
- Admin login/logout functionality
- Protected routes and API endpoints

### Student Management
- Complete CRUD operations for students
- Department-wise student filtering
- Student profile management with semester and admission year tracking

### Teacher Management
- Teacher profile management
- Department assignment
- Qualification and experience tracking

### Department & Subject Management
- Department CRUD with head of department assignment
- Subject management with credit system
- Teacher-subject assignments

### Attendance Management
- Daily attendance recording
- Attendance trend analytics with interactive charts
- Subject-wise attendance tracking
- Real-time attendance percentage calculations

### Task Management
- Task creation with priority levels
- Status tracking (pending, in-progress, completed)
- Due date management

### Dashboard & Analytics
- Real-time statistics display
- Interactive attendance trend charts (Recharts)
- Subject performance bar charts
- Announcement system

### Reports & Analytics
- Student performance reports
- Teacher workload analysis
- Attendance analytics with trend visualization
- Department-wise statistics

## 🛠️ Technology Stack

### Frontend
- **React.js** with TypeScript
- **Tailwind CSS** for styling
- **React Router** for navigation
- **Recharts** for data visualization
- **Heroicons** for icons
- **Context API** for state management

### Backend
- **FastAPI** with Python
- **PostgreSQL** database
- **SQLAlchemy** ORM
- **JWT Authentication** with python-jose
- **Pydantic** for data validation
- **Passlib** for password hashing

## 📁 Project Structure

```
college-admin-app/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI application entry point
│   │   ├── database.py          # Database configuration
│   │   ├── models.py            # SQLAlchemy models
│   │   ├── schemas.py           # Pydantic schemas
│   │   ├── config.py            # Configuration settings
│   │   └── routes/              # API route modules
│   │       ├── auth.py          # Authentication routes
│   │       ├── students.py      # Student management routes
│   │       ├── teachers.py      # Teacher management routes
│   │       ├── departments.py   # Department management routes
│   │       ├── subjects.py      # Subject management routes
│   │       ├── attendance.py    # Attendance management routes
│   │       ├── tasks.py         # Task management routes
│   │       └── reports.py       # Reports and analytics routes
│   ├── requirements.txt         # Python dependencies
│   └── .env                     # Environment variables
├── src/
│   ├── components/
│   │   ├── Layout/              # Layout components
│   │   ├── Auth/                # Authentication components
│   │   ├── Dashboard/           # Dashboard-specific components
│   │   └── Common/              # Reusable components
│   ├── contexts/                # React contexts
│   ├── pages/                   # Page components
│   └── App.tsx                  # Main application component
├── package.json                 # Node.js dependencies
└── README.md                    # Project documentation
```

## 🚦 Getting Started

### Prerequisites
- Node.js (v16 or higher)
- Python (v3.8 or higher)
- PostgreSQL (v12 or higher)

### Database Setup

1. **Install PostgreSQL** and create a database:
```sql
CREATE DATABASE college_admin;
CREATE USER postgres WITH PASSWORD 'password';
GRANT ALL PRIVILEGES ON DATABASE college_admin TO postgres;
```

2. **Update database configuration** in `backend/.env`:
```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/college_admin
SECRET_KEY=your-super-secret-jwt-key-change-this-in-production
```

### Backend Setup

1. **Navigate to backend directory**:
```bash
cd backend
```

2. **Create and activate virtual environment**:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

4. **Run the FastAPI server**:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The backend API will be available at `http://localhost:8000`

### Frontend Setup

1. **Install dependencies**:
```bash
npm install
```

2. **Start the development server**:
```bash
npm run dev
```

The frontend application will be available at `http://localhost:5173`

### Initial Admin Account

To create an initial admin account, make a POST request to `/api/admin/register`:

```bash
curl -X POST "http://localhost:8000/api/admin/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@college.com",
    "password": "admin123",
    "full_name": "System Administrator"
  }'
```

Or use the pre-filled login form with:
- **Email**: admin@college.com
- **Password**: admin123

## 📊 API Documentation

Once the backend is running, visit `http://localhost:8000/docs` for interactive API documentation powered by FastAPI's automatic OpenAPI integration.

### Key API Endpoints

#### Authentication
- `POST /api/admin/login` - Admin login
- `POST /api/admin/register` - Admin registration
- `GET /api/admin/me` - Get current admin info

#### Students
- `GET /api/students` - List all students
- `POST /api/students` - Create new student
- `PUT /api/students/{id}` - Update student
- `DELETE /api/students/{id}` - Delete student

#### Dashboard
- `GET /api/dashboard/stats` - Get dashboard statistics
- `GET /api/reports/attendance-trend` - Get attendance trend data
- `GET /api/reports/subject-performance` - Get subject performance data

## 🎨 Features Highlights

### Interactive Dashboard
- Real-time statistics with animated counters
- Beautiful attendance trend charts using Recharts
- Subject performance visualization
- Recent announcements section

### Modern UI Design
- Clean, professional admin interface
- Responsive design for all device sizes
- Smooth transitions and hover effects
- Consistent color scheme and typography

### Robust Backend
- JWT-based authentication with secure password hashing
- Comprehensive API with proper error handling
- Database relationships with foreign keys
- Input validation using Pydantic schemas

### Data Analytics
- Attendance trend analysis over customizable periods
- Subject-wise performance metrics
- Student and teacher performance reports
- Real-time dashboard statistics

## 🔧 Development

### Running Tests
```bash
# Backend tests (if implemented)
cd backend
python -m pytest

# Frontend tests
npm test
```

### Building for Production
```bash
# Build frontend
npm run build

# Run backend in production mode
cd backend
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- FastAPI for the excellent Python web framework
- React team for the powerful frontend library
- Tailwind CSS for the utility-first CSS framework
- Recharts for beautiful and responsive charts

## 📞 Support

For support or questions, please open an issue in the GitHub repository or contact the development team.