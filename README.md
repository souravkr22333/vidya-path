# College & Career Recommendation Platform

## 🚀 Overview
Full-stack web application for college admissions prediction and career path recommendation using ML models. Features college predictor (NITs/IITs), career stream suggestions, user profiles.

**Tech Stack:**
- **Frontend**: Next.js 14 (App Router), TailwindCSS, TypeScript, React Context (Auth)
- **Backend**: Django REST Framework, DRF Serializers/Views, PostgreSQL (or SQLite), Joblib ML models
- **ML**: Scikit-learn models (`college_predictor_model.joblib`)
- **Auth**: Token-based authentication

## 📁 Project Structure
```
collageprejupiter/
├── backend/                 # Django API
│   ├── prediction/          # Core ML prediction app
│   │   ├── models.py        # CutoffData, UserProfile
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   └── ml_model.py
│   ├── career/              # Career recommendation
│   ├── backend/settings.py  # Django config
│   └── manage.py
├── frontend/                # Next.js App
│   ├── app/
│   │   ├── context/AuthContext.tsx
│   │   ├── profile/page.tsx  # Redesigned profile page
│   │   ├── dashboard/page.tsx
│   │   ├── login/register
│   │   └── components/ (Navbar, PredictionForm, etc.)
│   ├── tailwind.config.js
│   └── package.json
├── models/                  # ML artifacts
├── data CSVs               # College data (NIT, IIT, comprehensive)
└── TODO_*.md              # Feature todos
```

## ✨ Features
1. **College Predictor**: ML model predicts colleges based on rank, category, cutoff data
2. **Career Recommendation**: AI-powered stream/career suggestions for Class 12 students
3. **User Dashboard**: Personalized predictions, saved careers
4. **Profile Management**: Edit details, upload profile picture
5. **Auth**: Login/Register with token auth

## 🛠️ Setup & Installation

### Backend (Django)
```bash
cd backend
pip install -r requirement.txt
python manage.py migrate
python manage.py runserver
```
- Data import: `python import_data.py`, `python seed_career_questions.py`
- ML testing: `python test_ml_model.py`

### Frontend (Next.js)
```bash
cd frontend
npm install
npm run dev
```

### Environment
- Backend API: `http://127.0.0.1:8000`
- Frontend: `http://localhost:3000`
- Database: SQLite (`backend/db.sqlite3`)

## 🔌 API Endpoints
| Endpoint | Method | Description | Auth |
|----------|--------|-------------|------|
| `/api/auth/profile/` | GET/PUT | User profile CRUD | Token |
| `/api/prediction/` | POST | College prediction | Optional |
| `/api/career/` | POST | Career recommendation | Optional |

**Profile PUT payload** (FormData):
```
first_name, last_name, phone, role, image
```

## 🤖 ML Models
- **college_predictor_model.joblib**: Predicts colleges from rank+cutoffs
- Input: JEE rank, category, state
- Training: `train_model_script.py`
- Test: `test_ml_model.py`, `test_rank_15000.py`

## 🎨 Frontend Components
- **Navbar**: Navigation with auth logout
- **PredictionForm**: College prediction UI
- **ProfilePage**: Redesigned with TailwindCSS (glassmorphism, animations)
- **AuthContext**: Token/user state management

**Profile Page Features:**
- Avatar upload/preview
- Stats cards (mock)
- Edit form with validation
- Responsive, animated design

## 🚀 Development Workflow
1. Start backend: `cd backend && python manage.py runserver`
2. Start frontend: `cd frontend && npm run dev`
3. Import data if needed: `python backend/import_data.py`
4. Test ML: `python backend/test_ml_model.py`

## 📊 Data Sources
- NIT/IIT cutoff data (CSVs)
- Comprehensive college database
- Career question seeding

## 📝 TODOs
See `TODO_PROFILE_REDESIGN.md`, `TODO_CLOUDINARY.md`, `TODO_PROFILE.md`

## 🔒 Security Notes
- Token auth only (DRF TokenAuthentication)
- Profile image stored in `backend/media/profiles/`
- No rate limiting (add in production)

## 🚧 Pending
- Cloudinary integration for images
- Real-time notifications
- Advanced ML retraining pipeline
- Dark mode
- PWA support

## 🤝 Contributing
1. Fork & clone
2. Setup both frontend/backend
3. Create feature branch
4. Submit PR to `main`

**Happy Coding! 🎓✨**

