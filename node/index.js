const express = require('express');
const path = require('path');

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(express.json());
app.use(express.static(path.join(__dirname, 'public')));

// In-memory data store for PG listings
let pgListings = [
    {
        id: 1,
        name: "Zolo Stays - Indiranagar",
        type: "PG",
        location: "Indiranagar, Bangalore",
        price: 12000,
        rating: 4.5,
        amenities: ["WiFi", "Food", "AC", "Laundry"],
        image: "https://images.unsplash.com/photo-1555854877-bab0e564b8d5?w=400",
        available: true
    },
    {
        id: 2,
        name: "Star Hostel - Koramangala",
        type: "Hostel",
        location: "Koramangala, Bangalore",
        price: 8000,
        rating: 4.2,
        amenities: ["WiFi", "CCTV", "Parking", "Gym"],
        image: "https://images.unsplash.com/photo-1554995207-c18c203602cb?w=400",
        available: true
    },
    {
        id: 3,
        name: "PG Paradise - HSR Layout",
        type: "PG",
        location: "HSR Layout, Bangalore",
        price: 15000,
        rating: 4.8,
        amenities: ["WiFi", "Food", "AC", "Laundry", "Power Backup"],
        image: "https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?w=400",
        available: false
    },
    {
        id: 4,
        name: "Backpackers Den - Whitefield",
        type: "Hostel",
        location: "Whitefield, Bangalore",
        price: 6000,
        rating: 4.0,
        amenities: ["WiFi", "Common Kitchen", "Bunk Beds", "Locker"],
        image: "https://images.unsplash.com/photo-1560185009-dddeb820c7b6?w=400",
        available: true
    },
    {
        id: 5,
        name: "Comfort PG - Marathahalli",
        type: "PG",
        location: "Marathahalli, Bangalore",
        price: 11000,
        rating: 4.3,
        amenities: ["WiFi", "Food", "AC", "Laundry", "TV"],
        image: "https://images.unsplash.com/photo-1560185008-5c3c9c2ca87a?w=400",
        available: true
    },
    {
        id: 6,
        name: "Green View Hostel - JP Nagar",
        type: "Hostel",
        location: "JP Nagar, Bangalore",
        price: 7500,
        rating: 4.1,
        amenities: ["WiFi", "Garden", "Parking", "Study Room"],
        image: "https://images.unsplash.com/photo-1554995207-c18c203602cb?w=400",
        available: true
    }
];

// API Routes
app.get('/api/listings', (req, res) => {
    const { type, minPrice, maxPrice, available } = req.query;
    let filtered = [...pgListings];

    if (type && type !== 'all') {
        filtered = filtered.filter(l => l.type.toLowerCase() === type.toLowerCase());
    }
    if (minPrice) {
        filtered = filtered.filter(l => l.price >= parseInt(minPrice));
    }
    if (maxPrice) {
        filtered = filtered.filter(l => l.price <= parseInt(maxPrice));
    }
    if (available === 'true') {
        filtered = filtered.filter(l => l.available === true);
    }

    res.json(filtered);
});

app.get('/api/listings/:id', (req, res) => {
    const listing = pgListings.find(l => l.id === parseInt(req.params.id));
    if (listing) {
        res.json(listing);
    } else {
        res.status(404).json({ error: 'Listing not found' });
    }
});

app.post('/api/contact', (req, res) => {
    const { name, email, phone, message, listingId } = req.body;
    console.log('Contact inquiry:', { name, email, phone, message, listingId });
    res.json({ success: true, message: 'Thank you! We will contact you soon.' });
});

// Serve HTML for all other routes
app.get('*', (req, res) => {
    res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

app.listen(PORT, () => {
    console.log(`🚀 PG Stays Platform is running on http://localhost:${PORT}`);
    console.log(`📱 Open your browser and visit the URL above`);
});
