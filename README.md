# 🏎️ F1 Race Intelligence Platform

A Streamlit web application that predicts Formula 1 race outcomes and explores driver performance, powered by pre-trained machine learning models.

## Features

- **🏆 Race Winner Prediction** — predict the winner of a selected Grand Prix
- **🥉 Podium Prediction** — forecast podium finishers
- **🔟 Top 10 Prediction** — estimate which drivers finish in the points
- **📍 Finishing Position Prediction** — predict a driver's final position
- **📊 Driver Performance Analysis** — historical stats and race history
- **⚔️ Driver Comparison** — head-to-head statistics and visual charts

The app includes a video background, team/driver imagery, and sound effects for an immersive race-weekend feel.

## Tech Stack

- **Streamlit** — web app framework
- **pandas / numpy** — data processing
- **scikit-learn / joblib / statsmodels** — machine learning models
- **Plotly / matplotlib** — interactive visualizations

## Project Structure

```
app.py                 # Main Streamlit application
master_full.csv        # Race/driver dataset
*.pkl                  # Pre-trained models (winner, podium, top 10, position)
requirements.txt       # Python dependencies
F1 Intro.mp4           # Background video
*.mp3                  # Sound effects
*.png                  # Logos and images
```

## Getting Started

1. **Clone the repository**

   ```bash
   git clone https://github.com/dharharshit999/Summer-Training.git
   cd Summer-Training
   ```

2. **Create a virtual environment (recommended)**

   ```bash
   python -m venv venv
   ```

   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app**

   ```bash
   streamlit run app.py
   ```

   Then open the URL shown in the terminal (usually http://localhost:8501).

## Requirements

- Python 3.12+
- See `requirements.txt` for the full dependency list
