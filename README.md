# Interview Answer Strength Checker

A fullstack web app that checks how strong your 
interview introduction is. You paste your intro, 
and it gives you a score out of 10 along with 
feedback on what to improve.

I built this because I wanted something that could 
actually tell me if my interview intro was good 
before I went into a real interview.

## Project Structure

interview-checker/
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── backend/
│   ├── main.py
│   └── requirements.txt

## Tech Stack

- Frontend: HTML, CSS, JavaScript
- Backend: Python, FastAPI
- Frontend deployed on: GitHub Pages
- Backend deployed on: Render

## Live Demo

https://shravaniii2606.github.io/interview-checker-frontend/

## How it works

The frontend takes your interview answer as input 
and sends it to the FastAPI backend. The backend 
analyzes the text based on keyword matching and 
scoring logic, then returns a score out of 10 
with feedback. The result is displayed on the page.

## How to Run Locally

1. Install dependencies:
   pip install -r requirements.txt

2. Start the backend:
   uvicorn main:app --reload

3. Open frontend/index.html in your browser
   or visit the live demo link above

## What I learned

- Building and deploying a fullstack app across 
  two platforms (GitHub Pages + Render)
- Sending and receiving data between frontend 
  and backend using Fetch API
- Text analysis logic in Python
- Handling CORS in FastAPI for cross-origin requests
