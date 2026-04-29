from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import os
import sys

app = Flask(__name__, static_folder='static', static_url_path='')
CORS(app)

# Use a valid port number (NOT 0000)
PORT = 5000

# In-memory database for restaurants
restaurants = [
    {
        "id": 1,
        "name": "The Spice Garden",
        "cuisine": "Indian",
        "location": "Downtown",
        "price_range": "$$",
        "rating": 4.5,
        "delivery_time": "30-40 min",
        "image": "https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=400",
        "is_open": True,
        "veg_only": False,
        "features": ["Dine-in", "Takeaway", "Delivery"]
    },
    {
        "id": 2,
        "name": "Pizza Heaven",
        "cuisine": "Italian",
        "location": "Uptown",
        "price_range": "$$",
        "rating": 4.3,
        "delivery_time": "25-35 min",
        "image": "https://images.unsplash.com/photo-1513104890138-7c749659a591?w=400",
        "is_open": True,
        "veg_only": False,
        "features": ["Delivery", "Takeaway"]
    },
    {
        "id": 3,
        "name": "Sushi Master",
        "cuisine": "Japanese",
        "location": "Eastside",
        "price_range": "$$$",
        "rating": 4.7,
        "delivery_time": "40-50 min",
        "image": "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=400",
        "is_open": True,
        "veg_only": False,
        "features": ["Dine-in", "Sushi Bar"]
    }
]

# Menu items for each restaurant
menus = {
    1: [
        {"name": "Butter Chicken", "price": 350, "veg": False, "popular": True},
        {"name": "Dal Makhani", "price": 250, "veg": True, "popular": True},
        {"name": "Naan", "price": 40, "veg": True, "popular": False}
    ],
    2: [
        {"name": "Margherita Pizza", "price": 299, "veg": True, "popular": True},
        {"name": "Pepperoni Pizza", "price": 399, "veg": False, "popular": True},
        {"name": "Garlic Bread", "price": 99, "veg": True, "popular": False}
    ],
    3: [
        {"name": "California Roll", "price": 450, "veg": False, "popular": True},
        {"name": "Miso Soup", "price": 150, "veg": True, "popular": False},
        {"name": "Sashimi Platter", "price": 899, "veg": False, "popular": True}
    ]
}

# API Routes
@app.route('/')
def serve_index():
    return send_from_directory('static', 'index.html')

@app.route('/api/restaurants', methods=['GET'])
def get_restaurants():
    cuisine = request.args.get('cuisine')
    veg_only = request.args.get('veg_only')
    open_now = request.args.get('open_now')
    search = request.args.get('search')
    
    filtered = restaurants.copy()
    
    if cuisine and cuisine != 'all':
        filtered = [r for r in filtered if r['cuisine'].lower() == cuisine.lower()]
    
    if veg_only == 'true':
        filtered = [r for r in filtered if r['veg_only'] == True]
    
    if open_now == 'true':
        filtered = [r for r in filtered if r['is_open'] == True]
    
    if search:
        filtered = [r for r in filtered if search.lower() in r['name'].lower() or search.lower() in r['cuisine'].lower()]
    
    return jsonify(filtered)

@app.route('/api/restaurants/<int:restaurant_id>', methods=['GET'])
def get_restaurant(restaurant_id):
    restaurant = next((r for r in restaurants if r['id'] == restaurant_id), None)
    if restaurant:
        menu = menus.get(restaurant_id, [])
        return jsonify({**restaurant, 'menu': menu})
    return jsonify({'error': 'Restaurant not found'}), 404

@app.route('/api/order', methods=['POST'])
def place_order():
    data = request.json
    print(f"New order received: {data}")
    return jsonify({
        'success': True,
        'order_id': 'ORD' + str(hash(str(data)))[:8],
        'message': 'Order placed successfully!'
    })

@app.route('/api/contact', methods=['POST'])
def contact():
    data = request.json
    print(f"Contact inquiry: {data}")
    return jsonify({
        'success': True,
        'message': 'Thank you! We will get back to you soon.'
    })

if __name__ == '__main__':
    print("\n" + "="*50)
    print("🍕 RESTAURANT PLATFORM")
    print("="*50)
    print(f"\n✅ Server is running successfully!")
    print(f"📱 Access the application at:")
    print(f"   → http://localhost:{PORT}")
    print(f"   → http://127.0.0.1:{PORT}")
    print(f"\n⚠️  IMPORTANT:")
    print(f"   • Make sure 'static/index.html' exists")
    print(f"   • Make sure 'static/css/style.css' exists")
    print(f"   • Press Ctrl+C to stop the server")
    print("\n" + "="*50 + "\n")
    
    try:
        app.run(host='0.0.0.0', port=PORT, debug=True, use_reloader=False)
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        print(f"\n🔧 Troubleshooting:")
        print(f"   1. Port {PORT} might be in use. Try changing PORT in app.py")
        print(f"   2. Check if Python is installed correctly")
        print(f"   3. Run 'pip install Flask flask-cors'")
        sys.exit(1)
