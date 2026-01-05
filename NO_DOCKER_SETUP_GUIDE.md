# 🚀 Running SwiftBox WITHOUT Docker - Windows Native Setup

This guide shows you how to run your SwiftBox delivery platform **without Docker** by installing MongoDB and Neo4j directly on Windows.

---

## 📋 What You'll Install

1. **MongoDB Community Edition** - Direct Windows installation
2. **Neo4j Desktop** - Windows application with built-in browser
3. Your Python and Node.js are already installed ✅

---

## 🗄️ PART 1: Install MongoDB on Windows

### Step 1: Download MongoDB Community Edition

1. Visit: **https://www.mongodb.com/try/download/community**
2. Select:
   - **Version**: Latest (7.0 or higher)
   - **Platform**: Windows x64
   - **Package**: MSI
3. Click **Download**

### Step 2: Install MongoDB

1. **Run the MSI installer** you downloaded
2. **Choose Setup Type**: Select **"Complete"**
3. **Service Configuration**:
   - ✅ Check **"Install MongoDB as a Service"**
   - Service Name: `MongoDB`
   - Data Directory: `C:\Program Files\MongoDB\Server\7.0\data`
   - Log Directory: `C:\Program Files\MongoDB\Server\7.0\log`
4. **MongoDB Compass**: You can install it (optional GUI for MongoDB)
5. Click **Install**
6. Wait for installation to complete
7. Click **Finish**

### Step 3: Verify MongoDB Installation

Open PowerShell and run:

```powershell
# Check if MongoDB service is running
Get-Service MongoDB

# You should see Status: Running
```

### Step 4: Test MongoDB Connection

```powershell
# Connect to MongoDB shell (if installed)
mongosh

# Or check if it's listening on port 27017
Test-NetConnection localhost -Port 27017
```

### Step 5: Add MongoDB to PATH (if needed)

If commands don't work, add MongoDB to your PATH:

1. Open **System Properties** → **Environment Variables**
2. Under **System Variables**, find **Path**
3. Click **Edit** → **New**
4. Add: `C:\Program Files\MongoDB\Server\7.0\bin`
5. Click **OK** on all dialogs
6. **Restart PowerShell**

---

## 🔗 PART 2: Install Neo4j Desktop on Windows

Neo4j Desktop is much easier than Docker - it's a complete application with a built-in web browser!

### Step 1: Download Neo4j Desktop

1. Visit: **https://neo4j.com/download/**
2. Click **"Download Neo4j Desktop"**
3. Fill in the form (or skip with a dummy email)
4. You'll receive an **Activation Key** - **SAVE THIS!**
5. Download the Windows installer (`.exe`)

### Step 2: Install Neo4j Desktop

1. **Run the installer** (.exe file)
2. Follow the installation wizard
3. Click **Install**
4. Launch **Neo4j Desktop** when installation completes

### Step 3: Set Up Neo4j Desktop

1. **First Launch**: Enter the **Activation Key** you received
2. Click **Activate**
3. You'll see the Neo4j Desktop interface

### Step 4: Create a Database

1. Click **"+ New"** → **"Create project"**
2. Name your project: `SwiftBox`
3. Click **"Add"** → **"Local DBMS"**
4. Configure:
   - **Name**: `delivery-db`
   - **Password**: `neo4jpassword` (use exactly this to match your .env file)
   - **Version**: Latest Neo4j version
5. Click **"Create"**

### Step 5: Start Neo4j Database

1. Find your `delivery-db` in the project
2. Click **"Start"** button
3. Wait for it to show **"Running"** (green status)
4. Click **"Open"** → **"Neo4j Browser"**

This opens the **Neo4j Browser** in your web browser at: **http://localhost:7474**

### Step 6: First Login to Neo4j Browser

1. **Connect URL**: `bolt://localhost:7687` (should be pre-filled)
2. **Username**: `neo4j`
3. **Password**: `neo4jpassword` (what you set in Step 4)
4. Click **Connect**

✅ **You should now see the Neo4j Browser interface!**

---

## 🐍 PART 3: Configure Your Project

Since you're not using Docker, you need to ensure your `.env` file has the correct settings.

### Check Your .env File

Open: `c:\Users\Admin\Music\PYTHON_PROJECT1\.env`

It should contain:

```env
DB_NAME=delivery_app
DB_USER=admin
DB_PASSWORD=admin123
DB_HOST=localhost
DB_PORT=27017

# Neo4j Configuration
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=neo4jpassword
```

✅ **These settings should work with your native installations!**

---

## 🚀 PART 4: Run Your Application

Now that MongoDB and Neo4j are running natively, you can start your project!

### Step 1: Verify Databases Are Running

**MongoDB:**
```powershell
Get-Service MongoDB
# Should show "Running"
```

**Neo4j:**
- Open Neo4j Desktop
- Ensure your database shows "Running" (green)

### Step 2: Set Up Backend

Open PowerShell:

```powershell
# Navigate to project
cd C:\Users\Admin\Music\PYTHON_PROJECT1

# Activate virtual environment
.\venv\Scripts\activate

# Install dependencies (if not done yet)
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create admin user (optional)
python manage.py createsuperuser

# Sync data to Neo4j
python sync_to_neo4j.py

# Add sample products (optional)
python add_more_products.py

# Start backend server
python manage.py runserver
```

✅ **Backend running at: http://localhost:8000**

### Step 3: Start Frontend

Open **NEW PowerShell window**:

```powershell
# Navigate to frontend
cd C:\Users\Admin\Music\PYTHON_PROJECT1\frontend

# Install dependencies (if not done yet)
npm install

# Start React app
npm start
```

✅ **Frontend will open at: http://localhost:3000**

---

## 🌐 Access Your Application

| Service | URL | Credentials |
|---------|-----|-------------|
| **Main App (React)** | http://localhost:3000 | Sign up in app |
| **Django Admin** | http://localhost:8000/admin/ | Your superuser |
| **Backend API** | http://localhost:8000/api/ | N/A |
| **Neo4j Browser** | http://localhost:7474 | neo4j / neo4jpassword |
| **Neo4j Desktop** | Desktop App | Graphical interface |

---

## 🔄 Starting/Stopping Services

### MongoDB

**Check Status:**
```powershell
Get-Service MongoDB
```

**Stop:**
```powershell
Stop-Service MongoDB
```

**Start:**
```powershell
Start-Service MongoDB
```

**Restart:**
```powershell
Restart-Service MongoDB
```

### Neo4j

Use **Neo4j Desktop** application:
1. Open Neo4j Desktop
2. Find your database
3. Click **Start** or **Stop** button

---

## 📝 Daily Startup Checklist

Every time you want to work on the project:

- [ ] **MongoDB**: Should auto-start with Windows (check with `Get-Service MongoDB`)
- [ ] **Neo4j**: Open Neo4j Desktop and click "Start" on your database
- [ ] **Backend**: 
  ```powershell
  cd C:\Users\Admin\Music\PYTHON_PROJECT1
  .\venv\Scripts\activate
  python manage.py runserver
  ```
- [ ] **Frontend** (new terminal):
  ```powershell
  cd C:\Users\Admin\Music\PYTHON_PROJECT1\frontend
  npm start
  ```
- [ ] **Browser**: http://localhost:3000

---

## 🆘 Troubleshooting

### MongoDB Won't Start

**Check if service exists:**
```powershell
Get-Service MongoDB
```

**If service doesn't exist**, start MongoDB manually:
```powershell
cd "C:\Program Files\MongoDB\Server\7.0\bin"
.\mongod.exe --dbpath "C:\Program Files\MongoDB\Server\7.0\data"
```

### Neo4j Won't Start

1. Open **Neo4j Desktop**
2. Click on your database
3. Check **logs** tab for errors
4. Try **"Stop"** then **"Start"** again
5. If issues persist, try recreating the database with same password

### Connection Errors in Django

**MongoDB connection error:**
- Verify MongoDB service is running: `Get-Service MongoDB`
- Check `.env` file has `DB_HOST=localhost` and `DB_PORT=27017`

**Neo4j connection error:**
- Verify database is "Running" in Neo4j Desktop (green status)
- Check `.env` has correct password: `NEO4J_PASSWORD=neo4jpassword`
- Ensure URI is: `NEO4J_URI=bolt://localhost:7687`

### Port Conflicts

**Check what's using a port:**
```powershell
# MongoDB port
netstat -ano | findstr :27017

# Neo4j browser port
netstat -ano | findstr :7474

# Neo4j database port
netstat -ano | findstr :7687

# Django backend
netstat -ano | findstr :8000

# React frontend
netstat -ano | findstr :3000
```

---

## ✅ Comparison: Docker vs Native

| Aspect | Docker (Original) | Native Windows (Your Setup) |
|--------|-------------------|----------------------------|
| **Installation** | Need Docker Desktop | Direct MongoDB + Neo4j Desktop |
| **Compatibility** | Requires specific Windows | Works on any Windows |
| **Startup** | `docker start ...` | Service auto-starts / Desktop app |
| **Management** | Command line | Windows Services + Desktop GUI |
| **Easy to Remove** | Just delete containers | Standard Windows uninstall |
| **Neo4j Browser** | http://localhost:7474 | Same! http://localhost:7474 |
| **MongoDB Port** | 27017 | Same! 27017 |
| **Works?** | ✅ Yes | ✅ Yes! |

---

## 🎉 Advantages of Native Installation

✅ **No Docker Required** - Works on any Windows PC
✅ **Neo4j Desktop** - Beautiful GUI for managing databases
✅ **Auto-Start** - MongoDB starts automatically with Windows
✅ **Better Performance** - Native = no virtualization overhead
✅ **Easier Debugging** - Direct access to logs and configuration
✅ **Visual Management** - Neo4j Desktop provides graph visualization tools

---

## 📚 Additional Resources

### MongoDB
- **Documentation**: https://www.mongodb.com/docs/manual/
- **MongoDB Compass**: GUI tool for browsing data
- **Connection String**: `mongodb://localhost:27017`

### Neo4j
- **Neo4j Desktop Documentation**: https://neo4j.com/docs/desktop-manual/
- **Cypher Query Language**: https://neo4j.com/docs/cypher-manual/
- **Graph Examples**: Built into Neo4j Browser

---

## 🎯 Summary

You now have:
- ✅ MongoDB running natively on Windows (auto-starts)
- ✅ Neo4j Desktop with graphical interface
- ✅ Full web-based Neo4j Browser at http://localhost:7474
- ✅ All the same functionality as the Docker setup
- ✅ A working SwiftBox delivery platform!

**No Docker needed!** Your project will work exactly the same way. 🚀

---

**Next Steps**: Follow **PART 4** above to start your backend and frontend, then access your app at http://localhost:3000!
