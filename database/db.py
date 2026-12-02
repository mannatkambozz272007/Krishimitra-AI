"""database/db.py - SQLite Database persistence layer for KrishiMitra AI.
Stores prediction records, user inputs, outputs, models, and timestamps.
"""
import sqlite3
import json
from datetime import datetime
from typing import List, Dict, Any, Optional
import pandas as pd
from config import DB_PATH, DATABASE_DIR

def get_connection() -> sqlite3.Connection:
    """Create and return a database connection with row factory enabled."""
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize the SQLite schema if not already present."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                nitrogen REAL NOT NULL,
                phosphorus REAL NOT NULL,
                potassium REAL NOT NULL,
                temperature REAL NOT NULL,
                humidity REAL NOT NULL,
                ph REAL NOT NULL,
                rainfall REAL NOT NULL,
                recommended_crop TEXT NOT NULL,
                model_name TEXT NOT NULL,
                confidence REAL NOT NULL,
                alternatives_json TEXT,
                soil_status_summary TEXT,
                notes TEXT
            )
        """)
        conn.commit()

def save_prediction(
    n: float,
    p: float,
    k: float,
    temperature: float,
    humidity: float,
    ph: float,
    rainfall: float,
    recommended_crop: str,
    model_name: str,
    confidence: float,
    alternatives: List[Dict[str, Any]],
    soil_status_summary: str = "",
    notes: str = ""
) -> int:
    """Save an agronomic prediction record to the database and return record ID."""
    init_db()
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    alt_json = json.dumps(alternatives)
    
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO predictions (
                timestamp, nitrogen, phosphorus, potassium, temperature,
                humidity, ph, rainfall, recommended_crop, model_name,
                confidence, alternatives_json, soil_status_summary, notes
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            ts, n, p, k, temperature, humidity, ph, rainfall,
            recommended_crop, model_name, confidence, alt_json,
            soil_status_summary, notes
        ))
        conn.commit()
        return cursor.lastrowid

def get_all_predictions(
    search_query: Optional[str] = None,
    limit: int = 100
) -> List[Dict[str, Any]]:
    """Retrieve prediction records with optional search filter."""
    init_db()
    with get_connection() as conn:
        cursor = conn.cursor()
        query = "SELECT * FROM predictions"
        params = []
        
        if search_query and search_query.strip():
            query += " WHERE recommended_crop LIKE ? OR model_name LIKE ? OR notes LIKE ?"
            term = f"%{search_query.strip()}%"
            params.extend([term, term, term])
            
        query += " ORDER BY id DESC LIMIT ?"
        params.append(limit)
        
        cursor.execute(query, params)
        rows = cursor.fetchall()
        
        results = []
        for row in rows:
            d = dict(row)
            if d.get("alternatives_json"):
                try:
                    d["alternatives"] = json.loads(d["alternatives_json"])
                except Exception:
                    d["alternatives"] = []
            else:
                d["alternatives"] = []
            results.append(d)
        return results

def get_prediction_by_id(record_id: int) -> Optional[Dict[str, Any]]:
    """Retrieve a single prediction record by ID."""
    init_db()
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM predictions WHERE id = ?", (record_id,))
        row = cursor.fetchone()
        if not row:
            return None
        d = dict(row)
        if d.get("alternatives_json"):
            try:
                d["alternatives"] = json.loads(d["alternatives_json"])
            except Exception:
                d["alternatives"] = []
        else:
            d["alternatives"] = []
        return d

def delete_prediction(record_id: int) -> bool:
    """Delete a prediction record by ID."""
    init_db()
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM predictions WHERE id = ?", (record_id,))
        conn.commit()
        return cursor.rowcount > 0

def get_dashboard_stats() -> Dict[str, Any]:
    """Calculate live dashboard statistics from database records."""
    init_db()
    with get_connection() as conn:
        cursor = conn.cursor()
        
        # Total predictions count
        cursor.execute("SELECT COUNT(*) FROM predictions")
        total_predictions = cursor.fetchone()[0]
        
        if total_predictions == 0:
            return {
                "total_predictions": 0,
                "top_crop": "None Yet",
                "unique_crops": 0,
                "saved_reports": 0,
                "recent_records": [],
                "crop_distribution": {},
            }
            
        # Most recommended crop
        cursor.execute("""
            SELECT recommended_crop, COUNT(*) as cnt 
            FROM predictions 
            GROUP BY recommended_crop 
            ORDER BY cnt DESC 
            LIMIT 1
        """)
        top_row = cursor.fetchone()
        top_crop = top_row[0].title() if top_row else "None"
        
        # Distinct crops recommended
        cursor.execute("SELECT COUNT(DISTINCT recommended_crop) FROM predictions")
        unique_crops = cursor.fetchone()[0]
        
        # Crop distribution
        cursor.execute("""
            SELECT recommended_crop, COUNT(*) as cnt 
            FROM predictions 
            GROUP BY recommended_crop 
            ORDER BY cnt DESC
        """)
        dist_rows = cursor.fetchall()
        crop_distribution = {row[0].title(): row[1] for row in dist_rows}
        
        # Recent 5 records
        cursor.execute("SELECT * FROM predictions ORDER BY id DESC LIMIT 5")
        recent = [dict(r) for r in cursor.fetchall()]
        
        return {
            "total_predictions": total_predictions,
            "top_crop": top_crop,
            "unique_crops": unique_crops,
            "saved_reports": total_predictions,
            "recent_records": recent,
            "crop_distribution": crop_distribution,
        }

def export_to_dataframe() -> pd.DataFrame:
    """Export all predictions to a pandas DataFrame."""
    init_db()
    with get_connection() as conn:
        df = pd.read_sql_query("SELECT * FROM predictions ORDER BY id DESC", conn)
        return df
