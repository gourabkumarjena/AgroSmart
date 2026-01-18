# AgroSmart - AI for Sustainable Agriculture 🌱

AgroSmart is an AI-powered web application designed to help farmers and agricultural enthusiasts make data-driven decisions. By analyzing soil conditions and weather patterns, it recommends the most sustainable crop to plant and provides eco-friendly farming tips.

![AgroSmart Dashboard](frontend_screenshot.png)

## 📌 Problem Description
Farmers often face challenges in selecting the right crop due to changing climate patterns and soil degradation. Incorrect crop selection leads to:
*   **Low Yields**: Poor economic returns for farmers.
*   **Resource Wastage**: Excessive use of water and fertilizers.
*   **Soil Damage**: Depletion of essential nutrients.

**AgroSmart** addresses this by using Machine Learning to predict the optimal crop, ensuring high productivity and environmental sustainability (aligning with **SDG 2: Zero Hunger** and **SDG 12: Responsible Consumption**).

## 🤖 Machine Learning Model
*   **Algorithm**: Random Forest Classifier.
*   **Features Used**:
    *   **Soil**: Nitrogen (N), Phosphorus (P), Potassium (K), pH value.
    *   **Weather**: Temperature, Humidity, Rainfall.
*   **Training Data**: The model is trained on a synthetic dataset representing diverse agricultural conditions.
*   **Why Random Forest?**: It handles non-linear relationships well and is robust against overfitting, making it suitable for complex agricultural data.

## 🛠️ Tech Stack
This project is a **Full-Stack Application** built with:

### Frontend
*   **React (Vite)**: For a fast, interactive user interface.
*   **TailwindCSS v4**: For modern, responsive, and nature-inspired styling.
*   **Glassmorphism**: UI design style used for cards and elements.

### Backend
*   **Node.js (Express)**: REST API server.
*   **Child Process**: Spawns a Python script to execute the AI logic.

### AI Engine
*   **Python**: Core logic language.
*   **Scikit-Learn**: Library used for the Random Forest model.
*   **NumPy/Pandas**: Data manipulation.

## 📂 Project Structure
```
AgroSmart/
├── ai_engine/           # Python AI Logic
│   └── predict.py       # Script that loads model & predicts
│
├── backend/             # Node.js Server
│   ├── server.js        # Express API endpoints
│   └── package.json     # Backend dependencies
│
├── frontend/            # React Application
│   ├── src/
│   │   ├── App.jsx      # Main UI Component
│   │   └── index.css    # Tailwind Styling
│   ├── vite.config.js   # Vite Configuration
│   └── package.json     # Frontend dependencies
│
└── README.md            # Project Documentation
```

## 🚀 How to Run

1.  **Start the Backend**:
    ```bash
    cd backend
    npm install
    node server.js
    ```

2.  **Start the Frontend**:
    ```bash
    cd frontend
    npm install
    npm run dev
    ```

3.  **Open Browser**:
    Navigate to `http://localhost:5173` to use the app.
