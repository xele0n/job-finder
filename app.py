"""
LocalBiz Connect Pro - Main Flask Application
Smart lead generation tool with website analysis and email automation
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import os
from dotenv import load_dotenv

from database import Database
from places_api import PlacesAPI, BUSINESS_TYPES
from website_checker import WebsiteChecker
from email_generator import EmailGenerator

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')

# Initialize components
db = Database()
places_api = PlacesAPI()
website_checker = WebsiteChecker()
email_generator = EmailGenerator()


# ==================== WEB ROUTES ====================

@app.route('/')
def index():
    """Main dashboard page"""
    # Pass Google API key to frontend for autocomplete
    google_api_key = os.getenv('GOOGLE_MAPS_API_KEY', '')
    return render_template('index.html', google_api_key=google_api_key)


# ==================== API ROUTES ====================

@app.route('/api/search', methods=['POST'])
def search_businesses():
    """
    Search for businesses in a location
    
    Request JSON:
    {
        "location": "Taunton, UK",
        "business_types": ["restaurant", "cafe"],
        "radius": 5000,
        "auto_analyze": true
    }
    """
    try:
        data = request.get_json()
        
        location = data.get('location')
        business_types = data.get('business_types', ['establishment'])
        radius = data.get('radius', 5000)
        auto_analyze = data.get('auto_analyze', True)
        
        if not location:
            return jsonify({'error': 'Location is required'}), 400
        
        # Convert friendly names to API types
        api_types = []
        for btype in business_types:
            api_types.append(BUSINESS_TYPES.get(btype, btype))
        
        # Search for businesses
        businesses = places_api.search_multiple_types(
            location=location,
            business_types=api_types,
            radius=radius,
            max_per_type=15
        )
        
        if not businesses:
            return jsonify({
                'message': 'No businesses found',
                'businesses': []
            }), 200
        
        # Store businesses in database
        stored_ids = []
        for business in businesses:
            business_id = db.insert_business(business)
            if business_id:
                stored_ids.append(business_id)
                
                # Auto-analyze websites if requested
                if auto_analyze and business.get('website'):
                    try:
                        health_data = website_checker.check_website_health(business['website'])
                        db.update_website_analysis(business_id, {
                            'website_status': health_data['status'],
                            'health_score': health_data['score'],
                            'flags': health_data['flags']
                        })
                    except Exception as e:
                        print(f"Error analyzing {business['name']}: {e}")
        
        # Fetch stored businesses to return
        stored_businesses = [db.get_business(bid) for bid in stored_ids if db.get_business(bid)]
        
        return jsonify({
            'message': f'Found {len(stored_businesses)} businesses',
            'businesses': stored_businesses,
            'count': len(stored_businesses)
        }), 200
        
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        print(f"Search error: {e}")
        return jsonify({'error': 'Internal server error'}), 500


@app.route('/api/businesses', methods=['GET'])
def get_businesses():
    """
    Get all businesses with optional filters
    
    Query params:
    - website_status: Filter by status (No Website, Modern, Outdated, etc.)
    - location: Filter by location
    - business_type: Filter by business type
    """
    try:
        filters = {}
        
        if request.args.get('website_status'):
            filters['website_status'] = request.args.get('website_status')
        if request.args.get('location'):
            filters['location'] = request.args.get('location')
        if request.args.get('business_type'):
            filters['business_type'] = request.args.get('business_type')
        
        businesses = db.get_all_businesses(filters)
        stats = db.get_statistics()
        
        return jsonify({
            'businesses': businesses,
            'count': len(businesses),
            'statistics': stats
        }), 200
        
    except Exception as e:
        print(f"Get businesses error: {e}")
        return jsonify({'error': 'Internal server error'}), 500


@app.route('/api/business/<int:business_id>', methods=['GET'])
def get_business(business_id):
    """Get a single business by ID"""
    try:
        business = db.get_business(business_id)
        
        if not business:
            return jsonify({'error': 'Business not found'}), 404
        
        return jsonify({'business': business}), 200
        
    except Exception as e:
        print(f"Get business error: {e}")
        return jsonify({'error': 'Internal server error'}), 500


@app.route('/api/analyze/<int:business_id>', methods=['POST'])
def analyze_website(business_id):
    """
    Analyze or re-analyze a business's website
    """
    try:
        business = db.get_business(business_id)
        
        if not business:
            return jsonify({'error': 'Business not found'}), 404
        
        website = business.get('website')
        
        if not website:
            return jsonify({
                'message': 'No website to analyze',
                'status': 'No Website'
            }), 200
        
        # Perform health check
        health_data = website_checker.check_website_health(website)
        
        # Update database
        db.update_website_analysis(business_id, {
            'website_status': health_data['status'],
            'health_score': health_data['score'],
            'flags': health_data['flags']
        })
        
        # Get updated business
        updated_business = db.get_business(business_id)
        
        return jsonify({
            'message': 'Website analyzed successfully',
            'business': updated_business,
            'analysis': health_data
        }), 200
        
    except Exception as e:
        print(f"Analyze error: {e}")
        return jsonify({'error': 'Internal server error'}), 500


@app.route('/api/email/<int:business_id>', methods=['GET'])
def generate_email(business_id):
    """
    Generate personalized email for a business
    
    Query params:
    - custom_message: Optional custom message to include
    """
    try:
        business = db.get_business(business_id)
        
        if not business:
            return jsonify({'error': 'Business not found'}), 404
        
        custom_message = request.args.get('custom_message')
        
        # Generate email
        email = email_generator.generate_email(business, custom_message)
        
        return jsonify({
            'email': email,
            'business': business
        }), 200
        
    except Exception as e:
        print(f"Email generation error: {e}")
        return jsonify({'error': 'Internal server error'}), 500


@app.route('/api/email/<int:business_id>/preview', methods=['GET'])
def preview_email(business_id):
    """Get HTML preview of email"""
    try:
        business = db.get_business(business_id)
        
        if not business:
            return jsonify({'error': 'Business not found'}), 404
        
        email = email_generator.generate_email(business)
        html = email_generator.preview_email_html(email)
        
        return html, 200, {'Content-Type': 'text/html'}
        
    except Exception as e:
        print(f"Email preview error: {e}")
        return jsonify({'error': 'Internal server error'}), 500


@app.route('/api/bulk-analyze', methods=['POST'])
def bulk_analyze():
    """
    Analyze multiple businesses at once
    
    Request JSON:
    {
        "business_ids": [1, 2, 3, 4]
    }
    """
    try:
        data = request.get_json()
        business_ids = data.get('business_ids', [])
        
        if not business_ids:
            return jsonify({'error': 'No business IDs provided'}), 400
        
        results = []
        
        for business_id in business_ids:
            business = db.get_business(business_id)
            if business and business.get('website'):
                try:
                    health_data = website_checker.check_website_health(business['website'])
                    db.update_website_analysis(business_id, {
                        'website_status': health_data['status'],
                        'health_score': health_data['score'],
                        'flags': health_data['flags']
                    })
                    results.append({
                        'business_id': business_id,
                        'name': business['name'],
                        'status': 'analyzed',
                        'health_score': health_data['score']
                    })
                except Exception as e:
                    results.append({
                        'business_id': business_id,
                        'name': business.get('name', 'Unknown'),
                        'status': 'error',
                        'error': str(e)
                    })
        
        return jsonify({
            'message': f'Analyzed {len(results)} businesses',
            'results': results
        }), 200
        
    except Exception as e:
        print(f"Bulk analyze error: {e}")
        return jsonify({'error': 'Internal server error'}), 500


@app.route('/api/statistics', methods=['GET'])
def get_statistics():
    """Get overall statistics"""
    try:
        stats = db.get_statistics()
        return jsonify(stats), 200
    except Exception as e:
        print(f"Statistics error: {e}")
        return jsonify({'error': 'Internal server error'}), 500


@app.route('/api/business-types', methods=['GET'])
def get_business_types():
    """Get available business types"""
    return jsonify({
        'types': list(BUSINESS_TYPES.keys())
    }), 200


# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(e):
    return jsonify({'error': 'Not found'}), 404


@app.errorhandler(500)
def internal_error(e):
    return jsonify({'error': 'Internal server error'}), 500


# ==================== MAIN ====================

if __name__ == '__main__':
    print("🚀 LocalBiz Connect Pro starting...")
    print(f"📊 Dashboard: http://localhost:5000")
    print(f"🔌 API: http://localhost:5000/api/")
    
    # Check for API key
    if not os.getenv('GOOGLE_MAPS_API_KEY'):
        print("\n⚠️  WARNING: GOOGLE_MAPS_API_KEY not found!")
        print("   Create a .env file with your API key to use the search feature.")
    
    app.run(debug=True, host='0.0.0.0', port=5000)

