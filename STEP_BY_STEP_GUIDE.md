# 🚀 Complete Step-by-Step Guide to Run SwiftBox Delivery Platform

This guide will walk you through setting up and running your full-stack delivery platform with MongoDB and Neo4j on the web.

---

## 📋 Project Overview

**SwiftBox** is a modern delivery platform with:
- **Backend**: Django REST API with MongoDB (primary database)
- **Frontend**: React + TypeScript web application
- **Graph Database**: Neo4j for recommendations and analytics
- **Features**: User authentication, product catalog, shopping cart, orders, reviews, and AI-powered recommendations

---

## 🛠️ Prerequisites Check

Before starting, ensure you have these installed:

1. **Python 3.8+** - [Download Here](https://www.python.org/downloads/)
2. **Node.js 14+** and npm - [Download Here](https://nodejs.org/)
3. **Docker Desktop** - [Download Here](https://www.docker.com/products/docker-desktop/)

### Verify Installation:
```powershell
# Check Python
python --version

# Check Node.js and npm
node --version
npm --version

# Check Docker
docker --version
```

---

## 🎯 PART 1: Setting Up Databases

### Step 1: Start Docker Desktop
1. Open **Docker Desktop** application on Windows
2. Wait for it to fully start (the whale icon should be steady)
3. Ensure Docker is running in the system tray

### Step 2: Start MongoDB Container
```powershell
# Navigate to project directory
cd C:\Users\Admin\Music\PYTHON_PROJECT1

# Start MongoDB (runs on port 27017)
docker run -d --name mongodb-django -p 27017:27017 mongo:latest
```

**Verify MongoDB is running:**
```powershell
docker ps | findstr mongodb
```
You should see a container named `mongodb-django` running.

### Step 3: Start Neo4j Container
```powershell
# Start Neo4j (runs on ports 7474 for browser, 7687 for database)
docker run -d --name neo4j -p 7474:7474 -p 7687:7687 -e NEO4J_AUTH=neo4j/neo4jpassword neo4j:latest
```

**Important**: Wait 15-20 seconds for Neo4j to fully initialize!

**Verify Neo4j is running:**
```powershell
docker ps | findstr neo4j
```

### Step 4: Access Neo4j Browser (Web Interface)
1. Open your web browser
2. Go to: **http://localhost:7474**
3. Login with:
   - **Username**: `neo4j`
   - **Password**: `neo4jpassword`
   - **Connect URL**: `bolt://localhost:7687` (should be pre-filled)
4. Click **Connect**

✅ **You should now see the Neo4j Browser interface!**

---

## 🐍 PART 2: Setting Up Python Backend

### Step 5: Activate Virtual Environment
```powershell
# Navigate to project root (if not already there)
cd C:\Users\Admin\Music\PYTHON_PROJECT1

# Activate the virtual environment
.\venv\Scripts\activate
```

You should see `(venv)` prefix in your terminal prompt.

### Step 6: Install Python Dependencies
```powershell
# Install all required packages
pip install -r requirements.txt
```

This installs:
- Django 6.0
- Django REST Framework
- MongoDB backend
- Neo4j driver
- And other dependencies

### Step 7: Run Database Migrations
```powershell
# Apply MongoDB migrations
python manage.py migrate
```

### Step 8: Create Admin User (Optional but Recommended)
```powershell
# Create superuser for Django admin
python manage.py createsuperuser
```

Follow the prompts:
- Username: (choose your username)
- Email: (enter your email)
- Password: (choose a strong password)

### Step 9: Sync Data to Neo4j
```powershell
# Sync products and users to Neo4j graph database
python sync_to_neo4j.py
```

This creates the graph relationships in Neo4j for recommendations.

### Step 10: Add Sample Products (Optional)
```powershell
# Add more products to the catalog
python add_more_products.py
```

### Step 11: Start Django Backend Server
```powershell
# Start the backend API server
python manage.py runserver
```

✅ **Backend is now running at: http://localhost:8000**

**Keep this terminal window open!**

---

## ⚛️ PART 3: Setting Up React Frontend

### Step 12: Open New Terminal Window
Open a **NEW PowerShell/Terminal window** (keep the backend running in the other one)

### Step 13: Navigate to Frontend Directory
```powershell
cd C:\Users\Admin\Music\PYTHON_PROJECT1\frontend
```

### Step 14: Install Node Dependencies
```powershell
# Install all React dependencies
npm install
```

This may take a few minutes. It installs:
- React 19
- TypeScript
- React Router
- Axios
- Bootstrap
- And other frontend libraries

### Step 15: Start React Development Server
```powershell
# Start the frontend web application
npm start
```

This will:
1. Compile the React app
2. Automatically open your browser to **http://localhost:3000**
3. Enable hot-reload (changes auto-refresh)

✅ **Frontend is now running at: http://localhost:3000**

---

## 🌐 PART 4: Accessing Your Web Application

You now have everything running! Here's what you can access:

### 🎨 Main Web Application
**URL**: http://localhost:3000
- Browse products
- Sign up / Login
- Add items to cart
- Place orders
- View order history
- See personalized recommendations

### 🔧 Django Admin Panel
**URL**: http://localhost:8000/admin/
- Login with the superuser credentials you created
- Manage products, users, orders
- View all data in MongoDB

### 📊 Django API (Backend)
**URL**: http://localhost:8000/api/
- REST API endpoints
- Try: http://localhost:8000/api/products/
- Try: http://localhost:8000/api/popular/

### 🔗 Neo4j Browser (Graph Database Web Interface)
**URL**: http://localhost:7474
- Username: `neo4j`
- Password: `neo4jpassword`
- Visualize graph relationships
- Run Cypher queries

---

## 🧪 Testing the Application

### Test Basic Flow:
1. **Open**: http://localhost:3000
2. **Sign Up**: Create a new user account
3. **Browse**: View the product catalog
4. **Add to Cart**: Add some products
5. **Place Order**: Complete a test order
6. **Check Neo4j**: Go to http://localhost:7474 and run:
   ```cypher
   MATCH (n) RETURN n LIMIT 25
   ```
   You should see users, products, and relationships!

### Test Recommendations:
1. Log in to your account
2. Place a few orders
3. Visit the recommendations section
4. See AI-powered product suggestions based on Neo4j graph analysis

---

## 🎯 Neo4j Specific Web Features

### Accessing Neo4j Browser:
1. **URL**: http://localhost:7474
2. **Login**: neo4j / neo4jpassword
3. **Interface**: Full web-based graph database browser

### Useful Neo4j Queries to Run:

**View all nodes:**
```cypher
MATCH (n) RETURN n LIMIT 50
```

**See user purchase patterns:**
```cypher
MATCH (u:User)-[p:PURCHASED]->(prod:Product)
RETURN u.name, prod.name, p.quantity
```

**Find popular products:**
```cypher
MATCH (u:User)-[p:PURCHASED]->(prod:Product)
RETURN prod.name, COUNT(p) as purchases
ORDER BY purchases DESC
LIMIT 10
```

**View product categories:**
```cypher
MATCH (prod:Product)-[:BELONGS_TO]->(cat:Category)
RETURN cat.name, COUNT(prod) as product_count
```

---

## 🔄 How Data Syncs Between MongoDB and Neo4j

Your project uses **automatic synchronization**:

1. **MongoDB** (Primary): Stores all application data
2. **Neo4j** (Graph): Stores relationships for recommendations
3. **Auto-Sync**: Django signals automatically sync data when:
   - New user registers → Synced to Neo4j
   - Product created → Synced to Neo4j
   - Order placed → Creates PURCHASED relationships in Neo4j
   - Data deleted → Also removed from Neo4j

### Manual Re-sync (if needed):
```powershell
python sync_to_neo4j.py
```

---

## 🛑 Stopping the Application

### Stop Frontend:
In the terminal running React:
- Press `Ctrl + C`

### Stop Backend:
In the terminal running Django:
- Press `Ctrl + C`

### Stop Databases (when done working):
```powershell
# Stop MongoDB
docker stop mongodb-django

# Stop Neo4j
docker stop neo4j
```

### Restart Databases Later:
```powershell
# Start MongoDB
docker start mongodb-django

# Start Neo4j
docker start neo4j

# Wait 15 seconds for Neo4j to be ready
```

---

## 📝 Quick Start Checklist

Use this checklist each time you want to run the project:

- [ ] **Start Docker Desktop**
- [ ] **Start MongoDB**: `docker start mongodb-django` (or `docker run` if first time)
- [ ] **Start Neo4j**: `docker start neo4j` (or `docker run` if first time)
- [ ] **Wait 15 seconds** for Neo4j to initialize
- [ ] **Activate venv**: `.\venv\Scripts\activate`
- [ ] **Start Backend**: `python manage.py runserver`
- [ ] **Open new terminal**
- [ ] **Start Frontend**: `cd frontend` then `npm start`
- [ ] **Open Browser**: http://localhost:3000

---

## 🆘 Troubleshooting

### MongoDB won't connect:
```powershell
# Check if running
docker ps

# Restart if needed
docker restart mongodb-django
```

### Neo4j won't connect:
```powershell
# Check if running
docker ps

# Restart and wait
docker restart neo4j
timeout /t 15
```

### Port already in use:
```powershell
# Check what's using port 8000
netstat -ano | findstr :8000

# Check what's using port 3000
netstat -ano | findstr :3000
```

### Frontend won't start:
```powershell
# Clear cache and reinstall
cd frontend
rmdir /s /q node_modules
npm install
npm start
```

### Backend errors:
```powershell
# Reactivate environment
.\venv\Scripts\activate

# Reinstall dependencies
pip install -r requirements.txt

# Re-run migrations
python manage.py migrate
```

---

## 🎉 You're All Set!

Your full-stack delivery platform is now running with:
- ✅ React frontend on the web (http://localhost:3000)
- ✅ Django backend API (http://localhost:8000)
- ✅ MongoDB for data storage
- ✅ Neo4j web browser for graph visualization (http://localhost:7474)
- ✅ Automatic synchronization between databases
- ✅ AI-powered recommendations

### Key URLs to Remember:
| Service | URL | Credentials |
|---------|-----|-------------|
| **Frontend (Main App)** | http://localhost:3000 | Sign up in app |
| **Django Admin** | http://localhost:8000/admin/ | Superuser you created |
| **Backend API** | http://localhost:8000/api/ | N/A |
| **Neo4j Browser** | http://localhost:7474 | neo4j / neo4jpassword |

---

**Happy coding! 🚀**
