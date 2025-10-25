from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.utils import PlotlyJSONEncoder
import json
from typing import List, Dict, Any
import io
import base64

app = FastAPI(title="KMeeraj Data Science API", version="1.0.0")

# CORS middleware to allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # React dev server
        "http://localhost:3001",  # Alternative React dev server
        "https://*.amplifyapp.com",  # AWS Amplify domains
        "https://*.amplifyapp.com/*",  # AWS Amplify domains with paths
        "https://main.d*.amplifyapp.com",  # AWS Amplify main branch domains
        "https://main.d*.amplifyapp.com/*",  # AWS Amplify main branch domains with paths
        "https://*.railway.app",  # Railway domains
        "https://*.railway.app/*",  # Railway domains with paths
        "https://*.up.railway.app",  # Railway production domains
        "https://*.up.railway.app/*",  # Railway production domains with paths
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

# Set style for matplotlib
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

@app.get("/")
async def root():
    return {"message": "KMeeraj Data Science API", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "API is running"}

# Data Science endpoints
@app.get("/api/data-science/topics")
async def get_data_science_topics():
    """Get list of data science topics"""
    topics = [
        {
            "id": "statistics",
            "name": "Statistics",
            "description": "Descriptive and inferential statistics",
            "charts": ["histogram", "box_plot", "scatter_plot", "correlation_matrix"]
        },
        {
            "id": "data_visualization",
            "name": "Data Visualization",
            "description": "Creating meaningful visualizations",
            "charts": ["line_chart", "bar_chart", "heatmap", "pie_chart"]
        },
        {
            "id": "data_preprocessing",
            "name": "Data Preprocessing",
            "description": "Cleaning and preparing data",
            "charts": ["missing_data", "outlier_detection", "data_distribution"]
        },
        {
            "id": "exploratory_data_analysis",
            "name": "Exploratory Data Analysis",
            "description": "Understanding data patterns and relationships",
            "charts": ["pair_plot", "distribution_plot", "correlation_analysis"]
        }
    ]
    return {"topics": topics}

@app.get("/api/machine-learning/topics")
async def get_ml_topics():
    """Get list of machine learning topics"""
    topics = [
        {
            "id": "supervised_learning",
            "name": "Supervised Learning",
            "description": "Learning with labeled data",
            "charts": ["classification_metrics", "regression_plot", "feature_importance"]
        },
        {
            "id": "unsupervised_learning",
            "name": "Unsupervised Learning",
            "description": "Finding patterns in unlabeled data",
            "charts": ["clustering_plot", "pca_plot", "elbow_method"]
        },
        {
            "id": "deep_learning",
            "name": "Deep Learning",
            "description": "Neural networks and deep architectures",
            "charts": ["training_curves", "confusion_matrix", "feature_maps"]
        },
        {
            "id": "model_evaluation",
            "name": "Model Evaluation",
            "description": "Assessing model performance",
            "charts": ["roc_curve", "precision_recall", "learning_curves"]
        }
    ]
    return {"topics": topics}

# Chart generation endpoints
@app.post("/api/charts/generate")
async def generate_chart(chart_type: str, data_params: Dict[str, Any]):
    """Generate various types of charts"""
    try:
        if chart_type == "histogram":
            return await generate_histogram(data_params)
        elif chart_type == "scatter_plot":
            return await generate_scatter_plot(data_params)
        elif chart_type == "line_chart":
            return await generate_line_chart(data_params)
        elif chart_type == "bar_chart":
            return await generate_bar_chart(data_params)
        elif chart_type == "box_plot":
            return await generate_box_plot(data_params)
        elif chart_type == "heatmap":
            return await generate_heatmap(data_params)
        elif chart_type == "pie_chart":
            return await generate_pie_chart(data_params)
        else:
            raise HTTPException(status_code=400, detail=f"Unsupported chart type: {chart_type}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating chart: {str(e)}")

async def generate_histogram(params: Dict[str, Any]):
    """Generate histogram chart"""
    # Generate sample data
    data = np.random.normal(params.get('mean', 0), params.get('std', 1), params.get('size', 1000))
    
    fig = px.histogram(
        x=data,
        nbins=params.get('bins', 30),
        title=params.get('title', 'Histogram'),
        labels={'x': params.get('x_label', 'Value'), 'y': params.get('y_label', 'Frequency')}
    )
    
    return {"chart": json.loads(fig.to_json())}

async def generate_scatter_plot(params: Dict[str, Any]):
    """Generate scatter plot"""
    n_points = params.get('n_points', 100)
    x = np.random.randn(n_points)
    y = 2 * x + np.random.randn(n_points) * 0.5
    
    fig = px.scatter(
        x=x, y=y,
        title=params.get('title', 'Scatter Plot'),
        labels={'x': params.get('x_label', 'X'), 'y': params.get('y_label', 'Y')}
    )
    
    return {"chart": json.loads(fig.to_json())}

async def generate_line_chart(params: Dict[str, Any]):
    """Generate line chart"""
    x = np.linspace(0, 10, 100)
    y = np.sin(x) + np.random.normal(0, 0.1, 100)
    
    fig = px.line(
        x=x, y=y,
        title=params.get('title', 'Line Chart'),
        labels={'x': params.get('x_label', 'X'), 'y': params.get('y_label', 'Y')}
    )
    
    return {"chart": json.loads(fig.to_json())}

async def generate_bar_chart(params: Dict[str, Any]):
    """Generate bar chart"""
    categories = ['A', 'B', 'C', 'D', 'E']
    values = np.random.randint(1, 100, len(categories))
    
    fig = px.bar(
        x=categories, y=values,
        title=params.get('title', 'Bar Chart'),
        labels={'x': params.get('x_label', 'Category'), 'y': params.get('y_label', 'Value')}
    )
    
    return {"chart": json.loads(fig.to_json())}

async def generate_box_plot(params: Dict[str, Any]):
    """Generate box plot"""
    data = [np.random.normal(0, 1, 100) for _ in range(4)]
    labels = ['Group A', 'Group B', 'Group C', 'Group D']
    
    fig = go.Figure()
    for i, (d, label) in enumerate(zip(data, labels)):
        fig.add_trace(go.Box(y=d, name=label))
    
    fig.update_layout(
        title=params.get('title', 'Box Plot'),
        yaxis_title=params.get('y_label', 'Value')
    )
    
    return {"chart": json.loads(fig.to_json())}

async def generate_heatmap(params: Dict[str, Any]):
    """Generate heatmap"""
    size = params.get('size', 10)
    data = np.random.randn(size, size)
    
    fig = px.imshow(
        data,
        title=params.get('title', 'Heatmap'),
        color_continuous_scale='Viridis'
    )
    
    return {"chart": json.loads(fig.to_json())}

async def generate_pie_chart(params: Dict[str, Any]):
    """Generate pie chart"""
    labels = ['Category A', 'Category B', 'Category C', 'Category D']
    values = np.random.randint(10, 100, len(labels))
    
    fig = px.pie(
        values=values, names=labels,
        title=params.get('title', 'Pie Chart')
    )
    
    return {"chart": json.loads(fig.to_json())}

# Sample data endpoints
@app.get("/api/sample-data/{dataset}")
async def get_sample_data(dataset: str):
    """Get sample datasets for demonstration"""
    if dataset == "iris":
        from sklearn.datasets import load_iris
        iris = load_iris()
        df = pd.DataFrame(iris.data, columns=iris.feature_names)
        df['species'] = iris.target_names[iris.target]
        return {"data": df.to_dict('records'), "columns": df.columns.tolist()}
    
    elif dataset == "wine":
        from sklearn.datasets import load_wine
        wine = load_wine()
        df = pd.DataFrame(wine.data, columns=wine.feature_names)
        df['wine_type'] = wine.target_names[wine.target]
        return {"data": df.to_dict('records'), "columns": df.columns.tolist()}
    
    elif dataset == "random":
        # Generate random dataset
        np.random.seed(42)
        n_samples = 100
        data = {
            'x': np.random.randn(n_samples).tolist(),
            'y': np.random.randn(n_samples).tolist(),
            'category': np.random.choice(['A', 'B', 'C'], n_samples).tolist(),
            'value': np.random.uniform(0, 100, n_samples).tolist()
        }
        return {"data": data, "columns": list(data.keys())}
    
    else:
        raise HTTPException(status_code=404, detail=f"Dataset '{dataset}' not found")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
