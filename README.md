# AI Video Enhancement Suite

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new)

4 AI-powered video enhancement backends ready for cloud deployment.

## 🎬 Features

- **Video Upscaling** (2x/3x/4x) - OpenCV-based enhancement
- **Frame Interpolation** - TensorFlow FILM for smooth motion
- **Motion Deblur** - PyTorch Restormer for blur removal
- **Low-light Enhancement** - PyTorch FLOL for dark video enhancement

All backends include:
- ✅ PSNR/SSIM quality metrics
- ✅ Side-by-side comparison videos
- ✅ RESTful APIs with CORS
- ✅ Job-based processing with status tracking
- ✅ Docker support
- ✅ Cloud deployment ready (GCP, Azure)

## 🚀 Quick Start with GitHub Codespaces

### Method 1: One-Click Setup (Recommended)

1. Click the **"Code"** button → **"Codespaces"** → **"Create codespace on main"**
2. Wait 5-10 minutes for automatic setup
3. Start all backends:
   ```bash
   ./start_all.sh
   ```
4. Access APIs:
   - Upscaling: Port 5001
   - Frame Interpolation: Port 5002
   - Low-light: Port 5003
   - Deblur: Port 8000

### Method 2: Manual Setup

```bash
# Install dependencies
bash .devcontainer/setup.sh

# Download model weights (see below)

# Start backends
./start_all.sh
```

## 📦 Model Weights Setup

Some models require pre-trained weights:

### 1. Deblur (Restormer)
```bash
cd deblur-backend/experiments/pretrained_models
wget https://github.com/swz30/Restormer/releases/download/v1.0/motion_deblurring.pth -O Restormer-GoPro.pth
```

### 2. Low-light (FLOL)
```bash
cd lowlight-backend/lowlight/backend/FLOL-main/weights
# Download from FLOL repository or train your own
wget <FLOL_WEIGHTS_URL> -O flol_weights.pth
```

### 3. Frame Interpolation (FILM)
No download needed - automatically downloads from TensorFlow Hub on first run.

### 4. Upscaling
No weights needed - uses OpenCV.

## 🎯 API Usage

### Upload Video
```bash
curl -X POST http://localhost:5001/api/upload \
  -F "video=@your_video.mp4" \
  -F "scale_factor=2"
```

### Check Status
```bash
curl http://localhost:5001/api/status/<job_id>
```

### Download Result
```bash
curl http://localhost:5001/api/download/<job_id>/enhanced -o enhanced.mp4
```

## 🏗️ Project Structure

```
.
├── deblur-backend/              # FastAPI - Port 8000
│   ├── app.py
│   ├── restormer_model.py
│   └── experiments/pretrained_models/
│
├── denoiser-backened/DEnoiser/backend/  # Flask - Port 5001
│   └── app.py
│
├── frame-backend/               # Flask - Port 5002
│   ├── app.py
│   └── services/video_processor.py
│
├── lowlight-backend/lowlight/backend/   # Flask - Port 5003
│   ├── app.py
│   └── FLOL-main/
│
├── cloud-deployment/            # Cloud deployment configs
│   ├── upscaling-gcp/          # Google Cloud Run
│   └── upscaling-azure/        # Azure Container Instances
│
├── common_utils.py             # Shared utilities
└── start_all.sh               # Start all backends
```

## ☁️ Cloud Deployment

### Google Cloud Run (Recommended)
```bash
cd cloud-deployment/upscaling-gcp
gcloud run deploy video-upscaling-api --source . --region us-central1 --allow-unauthenticated
```

### Azure Container Instances
```bash
cd cloud-deployment/upscaling-azure
# See README.md for full commands
```

See `cloud-deployment/QUICKSTART.md` for detailed instructions.

## 🔧 Development

### Start Individual Backends

```bash
# Upscaling
cd denoiser-backened/DEnoiser/backend
export FLASK_RUN_PORT=5001
python app.py

# Frame Interpolation
cd frame-backend
export FLASK_RUN_PORT=5002
python app.py

# Low-light
cd lowlight-backend/lowlight/backend
export FLASK_RUN_PORT=5003
python app.py

# Deblur
cd deblur-backend
python app.py  # Runs on port 8000
```

### Install Dependencies Manually

```bash
# PyTorch (CPU)
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu

# TensorFlow
pip install tensorflow==2.15.0 tensorflow-hub==0.15.0

# Web frameworks
pip install fastapi uvicorn flask flask-cors werkzeug

# CV libraries
pip install opencv-python PyYAML tqdm scikit-image kornia==0.7.3
```

## 📊 Requirements

- Python 3.11+
- 4GB RAM minimum (8GB recommended)
- No GPU required (CPU-optimized)

## 🌐 Connect to React Frontend

```javascript
const API_ENDPOINTS = {
  upscaling: 'http://localhost:5001',
  interpolation: 'http://localhost:5002',
  lowlight: 'http://localhost:5003',
  deblur: 'http://localhost:8000'
};

const uploadVideo = async (file, service = 'upscaling') => {
  const formData = new FormData();
  formData.append('video', file);
  
  const response = await fetch(`${API_ENDPOINTS[service]}/api/upload`, {
    method: 'POST',
    body: formData
  });
  
  const { job_id } = await response.json();
  return job_id;
};
```

## 📝 Documentation

- [Complete Guide](PROJECT_COMPLETE.md)
- [Cloud Deployment Guide](cloud-deployment/QUICKSTART.md)
- [GCP Deployment](cloud-deployment/upscaling-gcp/README.md)
- [Azure Deployment](cloud-deployment/upscaling-azure/README.md)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test in Codespaces
5. Submit a pull request

## 📄 License

MIT License - feel free to use for commercial projects

## 🆘 Troubleshooting

### Codespaces won't start
- Check if you have available Codespaces hours
- Try deleting and recreating the codespace

### Dependencies fail to install
```bash
# Run setup again
bash .devcontainer/setup.sh
```

### Backend won't start
```bash
# Check if port is in use
lsof -i :5001

# View logs
python app.py 2>&1 | tee error.log
```

### Out of memory
- Increase Codespaces machine type (Settings → Machine type → 4-core)

## 🚀 Performance

| Operation | Time (CPU) | Memory |
|-----------|------------|--------|
| Upscaling (1080p, 2x) | ~3-5 min | ~2GB |
| Frame Interpolation | ~5-10 min | ~3GB |
| Deblur | ~2-4 min | ~2GB |
| Low-light | ~2-4 min | ~2GB |

## 💰 Cost Estimates

**GitHub Codespaces:**
- Free: 120 core-hours/month
- 2-core machine: ~60 hours free
- 4-core machine: ~30 hours free

**Cloud Deployment:**
- GCP Cloud Run: ~$15/month (100 videos)
- Azure ACI: ~$0.36/month (sporadic use)

## 🎓 Learn More

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [TensorFlow Hub](https://www.tensorflow.org/hub)
- [PyTorch Documentation](https://pytorch.org/docs/)

---

Made with ❤️ for AI video enhancement
