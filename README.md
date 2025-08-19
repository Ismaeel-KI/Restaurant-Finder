# Restaurant Finder

A simple web application to manage and search restaurants by location. Built with **FastAPI**, **SQLAlchemy**, **Jinja2**, and **Vanilla JS** for frontend interactivity.

---

## Features

- Add new restaurants with details: name, location, cuisine, rating, and Google Maps link.  
- Search restaurants by location in real-time.  
- Dynamic table display of restaurant results.  
- Clean, responsive UI with loading states and validation.  

---

## Tech Stack

- **Backend:** FastAPI, SQLAlchemy, Pydantic  
- **Frontend:** HTML, CSS, JavaScript, Jinja2 templates  
- **Database:** SQLite (development)  
- **Other:** Fetch API for AJAX requests  

---

## Installation

1. **Clone the repository**
   - git clone https://github.com/yourusername/restaurant-finder.git
   - cd restaurant-finder
  
---

2. **Create a virtual environment**
- python -m venv venv
- source venv/bin/activate   (Linux/Mac)
- venv\Scripts\activate     (Windows)

---

3. Install dependencies
- pip install -r requirements.txt
- Create a .env file

---

4. Run the application

- uvicorn main:app --reload
- Open your browser
- Go to http://127.0.0.1:8000 to see the homepage.

---

5. Project Structure

restaurant-finder/
├─ main.py         
├─ models.py        
├─ schemas.py        
├─ database.py        
├─ templates/        
│  ├─ index.html<br>
│  └─ add.html<br>
├─ static/        
├─ .env             
├─ requirements.txt
└─ README.md

---

6. Usage
- Add Restaurant: Click the “Add New Restaurant” button, fill the form, and submit.

- Search: Enter a location and click “Search” to find restaurants nearby.

---

7. Contributing
- Fork the repo

- Create a new branch (git checkout -b feature/my-feature)

- Commit your changes (git commit -m 'Add some feature')

- Push to the branch (git push origin feature/my-feature)

- Open a pull request

---

8. License
- MIT License © [Your Name]
---
