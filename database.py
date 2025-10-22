"""
Database module for LocalBiz Connect Pro
Handles SQLite database operations and business data storage
"""

import sqlite3
import json
from datetime import datetime
from typing import List, Dict, Optional


class Database:
    def __init__(self, db_path: str = "localbiz.db"):
        self.db_path = db_path
        self.init_db()
    
    def get_connection(self):
        """Get database connection"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # Return rows as dictionaries
        return conn
    
    def init_db(self):
        """Initialize database schema"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS businesses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                place_id TEXT UNIQUE,
                name TEXT NOT NULL,
                address TEXT,
                location TEXT,
                business_type TEXT,
                website TEXT,
                phone TEXT,
                rating REAL,
                user_ratings_total INTEGER,
                business_status TEXT,
                
                -- Website health analysis
                website_status TEXT,  -- 'No Website', 'Modern', 'Outdated', 'Slightly Outdated', 'Inaccessible'
                health_score INTEGER,  -- 0-100
                flags TEXT,  -- JSON array of issues
                
                -- Metadata
                analyzed_at TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        conn.commit()
        conn.close()
    
    def insert_business(self, business_data: Dict) -> Optional[int]:
        """Insert or update a business record"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Convert flags list to JSON string if present
            if 'flags' in business_data and isinstance(business_data['flags'], list):
                business_data['flags'] = json.dumps(business_data['flags'])
            
            # Check if business already exists
            cursor.execute("SELECT id FROM businesses WHERE place_id = ?", 
                          (business_data.get('place_id'),))
            existing = cursor.fetchone()
            
            if existing:
                # Update existing record
                business_data['updated_at'] = datetime.now().isoformat()
                set_clause = ', '.join([f"{k} = ?" for k in business_data.keys()])
                values = list(business_data.values()) + [business_data.get('place_id')]
                
                cursor.execute(f"""
                    UPDATE businesses 
                    SET {set_clause}
                    WHERE place_id = ?
                """, values)
                
                business_id = existing['id']
            else:
                # Insert new record
                columns = ', '.join(business_data.keys())
                placeholders = ', '.join(['?' for _ in business_data])
                
                cursor.execute(f"""
                    INSERT INTO businesses ({columns})
                    VALUES ({placeholders})
                """, list(business_data.values()))
                
                business_id = cursor.lastrowid
            
            conn.commit()
            return business_id
            
        except Exception as e:
            print(f"Error inserting business: {e}")
            conn.rollback()
            return None
        finally:
            conn.close()
    
    def get_business(self, business_id: int) -> Optional[Dict]:
        """Get a single business by ID"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM businesses WHERE id = ?", (business_id,))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            business = dict(row)
            # Parse flags JSON
            if business.get('flags'):
                try:
                    business['flags'] = json.loads(business['flags'])
                except:
                    business['flags'] = []
            return business
        return None
    
    def get_all_businesses(self, filters: Optional[Dict] = None) -> List[Dict]:
        """Get all businesses with optional filters"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        query = "SELECT * FROM businesses"
        params = []
        
        if filters:
            conditions = []
            if 'website_status' in filters:
                conditions.append("website_status = ?")
                params.append(filters['website_status'])
            if 'location' in filters:
                conditions.append("location = ?")
                params.append(filters['location'])
            if 'business_type' in filters:
                conditions.append("business_type = ?")
                params.append(filters['business_type'])
            
            if conditions:
                query += " WHERE " + " AND ".join(conditions)
        
        query += " ORDER BY created_at DESC"
        
        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()
        
        businesses = []
        for row in rows:
            business = dict(row)
            # Parse flags JSON
            if business.get('flags'):
                try:
                    business['flags'] = json.loads(business['flags'])
                except:
                    business['flags'] = []
            businesses.append(business)
        
        return businesses
    
    def update_website_analysis(self, business_id: int, analysis_data: Dict):
        """Update website health analysis for a business"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Convert flags to JSON
            if 'flags' in analysis_data and isinstance(analysis_data['flags'], list):
                analysis_data['flags'] = json.dumps(analysis_data['flags'])
            
            analysis_data['analyzed_at'] = datetime.now().isoformat()
            analysis_data['updated_at'] = datetime.now().isoformat()
            
            set_clause = ', '.join([f"{k} = ?" for k in analysis_data.keys()])
            values = list(analysis_data.values()) + [business_id]
            
            cursor.execute(f"""
                UPDATE businesses 
                SET {set_clause}
                WHERE id = ?
            """, values)
            
            conn.commit()
        except Exception as e:
            print(f"Error updating analysis: {e}")
            conn.rollback()
        finally:
            conn.close()
    
    def get_statistics(self) -> Dict:
        """Get overall statistics"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        stats = {}
        
        # Total businesses
        cursor.execute("SELECT COUNT(*) as count FROM businesses")
        stats['total'] = cursor.fetchone()['count']
        
        # By status
        cursor.execute("""
            SELECT website_status, COUNT(*) as count 
            FROM businesses 
            WHERE website_status IS NOT NULL
            GROUP BY website_status
        """)
        stats['by_status'] = {row['website_status']: row['count'] for row in cursor.fetchall()}
        
        # Average health score
        cursor.execute("SELECT AVG(health_score) as avg_score FROM businesses WHERE health_score IS NOT NULL")
        result = cursor.fetchone()
        stats['avg_health_score'] = round(result['avg_score'], 2) if result['avg_score'] else 0
        
        conn.close()
        return stats
    
    def clear_all(self):
        """Clear all business data (for testing)"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM businesses")
        conn.commit()
        conn.close()

