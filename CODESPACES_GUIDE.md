# GitHub Codespaces - Quick Start Guide

## 🎯 What is GitHub Codespaces?

GitHub Codespaces provides a complete development environment in the cloud. No local setup needed!

**Benefits:**
- ✅ No local Python/dependency installation
- ✅ Consistent environment for all developers
- ✅ Access from any device (even iPad/Chromebook)
- ✅ Pre-configured with all tools
- ✅ 120 free core-hours/month

## 🚀 Getting Started

### Step 1: Push to GitHub

```powershell
# On your local machine
cd d:\model4
.\prepare_github_repo.ps1

# Initialize git
cd github-repo
git init
git add .
git commit -m "Initial commit: AI Video Enhancement Suite"

# Create GitHub repo (using GitHub CLI)
gh repo create ai-video-enhancement --public --source=. --push

# Or create manually on GitHub.com and push
git remote add origin https://github.com/YOUR_USERNAME/ai-video-enhancement.git
git branch -M main
git push -u origin main
```

### Step 2: Open in Codespaces

1. Go to your GitHub repository
2. Click **"Code"** → **"Codespaces"** → **"Create codespace on main"**
3. Wait 5-10 minutes for automatic setup (runs `.devcontainer/setup.sh`)
4. Done! All dependencies installed automatically

### Step 3: Start Backends

```bash
# In Codespaces terminal
./start_all.sh

# Or start individually
cd denoiser-backened/DEnoiser/backend
FLASK_RUN_PORT=5001 python app.py
```

### Step 4: Access APIs

GitHub Codespaces will automatically forward ports. Click on the "PORTS" tab to see:
- Port 5001: Upscaling API
- Port 5002: Frame Interpolation API
- Port 5003: Low-light API
- Port 8000: Deblur API

Click "Open in Browser" to access each service.

## 📦 What Gets Installed Automatically

The `.devcontainer/setup.sh` script installs:
- PyTorch 2.x (CPU)
- TensorFlow 2.15.0
- FastAPI, Flask, Uvicorn
- OpenCV, scikit-image, kornia
- All other dependencies

**Total install time:** 5-10 minutes

## 🔧 Customizing Your Codespace

### Change Machine Type

Default: 2-core, 8GB RAM  
For faster processing: **Settings → Machine type → 4-core (16GB RAM)**

### Increase Timeout

Codespaces stop after 30 minutes of inactivity. To change:
**Settings → Timeout → Up to 4 hours**

## 💾 Model Weights

Some models need pre-trained weights. Download them in Codespaces:

```bash
# Deblur (Restormer)
cd deblur-backend/experiments/pretrained_models
wget https://github.com/swz30/Restormer/releases/download/v1.0/motion_deblurring.pth -O Restormer-GoPro.pth

# Low-light (FLOL)
cd lowlight-backend/lowlight/backend/FLOL-main/weights
# Add your weights download command here
```

**Note:** Weights are NOT committed to Git (too large). Each Codespace must download them once.

## 🎨 Developing in Codespaces

### VS Code Extensions

Pre-installed extensions:
- Python
- Pylance
- Jupyter

### Terminal

Full terminal access with sudo:
```bash
sudo apt-get install <package>
```

### File Editor

Full VS Code editor in your browser.

### Port Forwarding

Automatic HTTPS URLs for all forwarded ports. Share with team members!

## 💰 Cost

**Free Tier:**
- 120 core-hours/month
- 15 GB storage

**Usage examples:**
- 2-core machine: ~60 hours/month free
- 4-core machine: ~30 hours/month free

**Paid:**
- 2-core: $0.18/hour
- 4-core: $0.36/hour

**Tip:** Stop Codespace when not using! Auto-stops after 30 min idle.

## 🔄 Syncing Code

### From Codespaces to GitHub

```bash
git add .
git commit -m "Your changes"
git push
```

### From Local to Codespaces

```bash
# Local machine
git push

# Codespaces will show "Pull changes" notification
git pull
```

## 🎯 Best Practices

### 1. Stop When Not Using
Click "Stop codespace" in the Codespaces menu to save hours.

### 2. Use .gitignore
Already configured to exclude:
- `venv/`
- `uploads/`
- `outputs/`
- `*.mp4` files
- Model weights

### 3. Download Weights Once
Model weights persist in your Codespace until you delete it.

### 4. Use Environment Variables
```bash
export API_KEY=your_key
# Add to ~/.bashrc for persistence
```

### 5. Commit Often
Your code is automatically backed up to GitHub.

## 🐛 Troubleshooting

### Codespace Won't Start

**Issue:** "Could not create codespace"  
**Solution:** 
- Check free hours remaining (Settings → Billing)
- Try deleting old codespaces
- Check repository size (<1GB recommended)

### Dependencies Failed to Install

**Issue:** Setup script errors  
**Solution:**
```bash
# Re-run setup
bash .devcontainer/setup.sh

# Or install manually
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

### Backend Won't Start

**Issue:** Port already in use  
**Solution:**
```bash
# Find process
lsof -i :5001

# Kill it
kill -9 <PID>
```

### Out of Memory

**Issue:** "Killed" when processing video  
**Solution:**
- Upgrade to 4-core machine (16GB RAM)
- Process smaller videos
- Process one video at a time

### Slow Performance

**Issue:** Processing takes too long  
**Solution:**
- Use 4-core machine
- Check CPU usage: `htop`
- Consider deploying to cloud (GCP/Azure) instead

## 🚀 Advanced: Connect React Frontend

### Option 1: Same Codespace

```bash
# In your Codespace
cd /workspaces/ai-video-enhancement
npx create-react-app frontend
cd frontend

# Update API URLs to localhost
npm start
```

### Option 2: Separate Codespace

```javascript
// Use Codespace public URL
const API_URL = 'https://username-repo-xxxxx.github.dev';
```

## 📊 Monitoring Resource Usage

```bash
# Check CPU/Memory
htop

# Check disk space
df -h

# Check process
ps aux | grep python
```

## 🔒 Security

### Private vs Public Repository

**Public:** Code visible to everyone  
**Private:** Only you and collaborators

Model weights and API keys should NOT be committed.

### Secrets

Add secrets in repository settings:
```bash
# Access in Codespace
echo $MY_SECRET
```

## 📝 Example Workflow

```bash
# Day 1: Setup
1. Push code to GitHub
2. Open Codespaces
3. Wait for auto-setup
4. Download model weights
5. Test backends

# Day 2: Development
1. Open existing Codespace
2. Make changes
3. Test locally
4. Commit & push
5. Stop Codespace

# Day 3: Deployment
1. Open Codespace
2. Deploy to GCP/Azure
3. Test cloud deployment
4. Update React frontend
5. Stop Codespace
```

## 🎓 Resources

- [Codespaces Documentation](https://docs.github.com/codespaces)
- [Dev Container Spec](https://containers.dev/)
- [VS Code in Browser](https://code.visualstudio.com/docs/remote/codespaces)

---

**Ready to start?** Run `./prepare_github_repo.ps1` and push to GitHub! 🚀
