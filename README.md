# KMeeraj Data Science Backend API

A FastAPI-based backend service that provides data science and machine learning chart generation capabilities for the KMeeraj frontend application.

## 🚀 Features

- **Data Science Topics**: Statistics, Data Visualization, Data Preprocessing, EDA
- **Machine Learning Topics**: Supervised Learning, Unsupervised Learning, Deep Learning, Model Evaluation
- **Chart Generation**: Interactive charts using Plotly, Matplotlib, and Seaborn
- **Sample Datasets**: Iris, Wine, and custom random datasets
- **CORS Enabled**: Ready for frontend integration

## 📦 Dependencies

- **FastAPI**: Modern, fast web framework for building APIs
- **Uvicorn**: ASGI server for running the application
- **NumPy**: Numerical computing
- **Pandas**: Data manipulation and analysis
- **Matplotlib**: Static plotting
- **Seaborn**: Statistical data visualization
- **Plotly**: Interactive plotting
- **Scikit-learn**: Machine learning library
- **SciPy**: Scientific computing

## 🛠️ Setup

### Prerequisites

- Python 3.11+
- pyenv (for virtual environment management)

### Installation

1. **Create and activate virtual environment:**
   ```bash
   cd ~/Projects/kmeerajApp-backend
   pyenv virtualenv 3.11.10 kmeeraj-backend
   pyenv local kmeeraj-backend
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the server:**
   ```bash
   python main.py
   # or
   uvicorn main:app --host 0.0.0.0 --port 8000 --reload
   ```

## 📡 API Endpoints

### Health Check
- `GET /` - API information
- `GET /health` - Health check

### Data Science Topics
- `GET /api/data-science/topics` - Get data science topics

### Machine Learning Topics
- `GET /api/machine-learning/topics` - Get ML topics

### Chart Generation
- `POST /api/charts/generate` - Generate charts
  - Parameters: `chart_type`, `data_params`
  - Supported types: histogram, scatter_plot, line_chart, bar_chart, box_plot, heatmap, pie_chart

### Sample Data
- `GET /api/sample-data/{dataset}` - Get sample datasets
  - Available datasets: `iris`, `wine`, `random`

## 🔧 Usage Examples

### Get Data Science Topics
```bash
curl http://localhost:8000/api/data-science/topics
```

### Generate a Histogram
```bash
curl -X POST "http://localhost:8000/api/charts/generate" \
  -H "Content-Type: application/json" \
  -d '{"chart_type": "histogram", "data_params": {"mean": 0, "std": 1, "size": 1000}}'
```

### Get Sample Dataset
```bash
curl http://localhost:8000/api/sample-data/iris
```

## 🌐 Frontend Integration

The API is configured with CORS to allow requests from:
- `http://localhost:3000` (React dev server)
- `http://localhost:3001` (Alternative port)

## 📊 Chart Types Supported

### Data Science Charts
- **Histogram**: Distribution visualization
- **Scatter Plot**: Correlation analysis
- **Line Chart**: Time series data
- **Bar Chart**: Categorical data
- **Box Plot**: Statistical summaries
- **Heatmap**: Correlation matrices
- **Pie Chart**: Proportional data

### Machine Learning Visualizations
- **Classification Metrics**: ROC curves, confusion matrices
- **Regression Plots**: Prediction vs actual
- **Feature Importance**: Model interpretability
- **Clustering Plots**: K-means, hierarchical clustering
- **PCA Plots**: Dimensionality reduction
- **Training Curves**: Model performance over time

## 🔧 Development

### Running in Development Mode
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### API Documentation
Once running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 📁 Project Structure

```
kmeerajApp-backend/
├── main.py              # FastAPI application
├── requirements.txt     # Python dependencies
├── start.sh            # Startup script
└── README.md           # This file
```

## 🚀 Deployment

The backend is ready for deployment on platforms like:
- AWS EC2
- Google Cloud Run
- Heroku
- Docker containers

## 🔗 Frontend Integration

This backend is designed to work with the KMeeraj React frontend application, providing:
- Real-time chart generation
- Sample datasets for demonstrations
- Topic-based content organization
- Interactive data science and ML visualizations
