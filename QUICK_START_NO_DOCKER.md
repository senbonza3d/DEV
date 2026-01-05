# 🎯 Quick Reference: Running SwiftBox Without Docker

## Problem Solved
✅ Your laptop isn't compatible with Docker → **Use native Windows installations instead!**

## What to Install

### 1. MongoDB Community Edition (Windows)
- **Download**: https://www.mongodb.com/try/download/community
- **Choose**: Windows x64 MSI, Complete installation
- **Service**: Auto-starts with Windows
- **Port**: 27017 (same as Docker setup!)

### 2. Neo4j Desktop (Windows Application)
- **Download**: https://neo4j.com/download/
- **No command line needed** - It's a desktop app with GUI!
- **Built-in browser**: Includes Neo4j Browser interface
- **Port**: 7474 (browser), 7687 (database) - same as Docker!
- **Password**: Set to `neo4jpassword` to match your `.env` file

## Quick Start After Installation

```powershell
# 1. Check MongoDB is running (auto-starts)
Get-Service MongoDB

# 2. Start Neo4j Desktop app and click "Start" on your database

# 3. Start Backend
cd C:\Users\Admin\Music\PYTHON_PROJECT1
.\venv\Scripts\activate
python manage.py migrate
python sync_to_neo4j.py
python manage.py runserver

# 4. Start Frontend (new terminal)
cd C:\Users\Admin\Music\PYTHON_PROJECT1\frontend
npm start
```

## Access Points

| Service | URL |
|---------|-----|
| **React App** | http://localhost:3000 |
| **Neo4j Browser** | http://localhost:7474 |
| **Django Admin** | http://localhost:8000/admin/ |

## Full Instructions

See **[NO_DOCKER_SETUP_GUIDE.md](file:///c:/Users/Admin/Music/PYTHON_PROJECT1/NO_DOCKER_SETUP_GUIDE.md)** for complete step-by-step installation guide.

## Why This Works

✅ Same ports as Docker setup
✅ Same functionality
✅ Better performance (native)
✅ Easier Neo4j management (Desktop GUI)
✅ MongoDB auto-starts
✅ No virtualization needed

**Everything works the same - just without Docker!** 🚀
