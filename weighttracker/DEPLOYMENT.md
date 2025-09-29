# Deploy to Railway

## Quick Setup (5 minutes)

### Option 1: GitHub + Railway (Recommended)

1. **Create GitHub Repository**
   - Go to [github.com](https://github.com)
   - Click "New repository"
   - Name it `workout-tracker`
   - Make it public
   - Click "Create repository"

2. **Upload Your Code**
   - Download the Railway CLI: [railway.app/cli](https://railway.app/cli)
   - Or use GitHub Desktop to upload your files

3. **Deploy to Railway**
   - Go to [railway.app](https://railway.app)
   - Sign up with GitHub
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your `workout-tracker` repository
   - Railway will automatically detect it's a Python app

### Option 2: Direct Upload

1. **Zip Your Project**
   - Select all files in `/Users/mike/weighttracker/`
   - Create a zip file

2. **Deploy to Railway**
   - Go to [railway.app](https://railway.app)
   - Sign up
   - Click "New Project"
   - Select "Deploy from folder"
   - Upload your zip file

## What Happens Next

- Railway automatically detects Python
- Installs dependencies from `requirements.txt`
- Runs your app with `python app.py`
- Gives you a URL like: `https://workout-tracker-production.up.railway.app`

## Your App Will Be Live At:
`https://your-app-name.up.railway.app`

## Features Included:
- ✅ Automatic HTTPS
- ✅ Free tier (500 hours/month)
- ✅ Automatic deployments
- ✅ Custom domains
- ✅ Environment variables

## Need Help?
- Railway Docs: [docs.railway.app](https://docs.railway.app)
- Support: [railway.app/support](https://railway.app/support)
