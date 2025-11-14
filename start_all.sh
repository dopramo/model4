#!/bin/bash
# Start all AI video enhancement backends

echo "========================================="
echo "Starting All AI Video Enhancement Backends"
echo "========================================="
echo ""

# Function to start a backend
start_backend() {
    local name=$1
    local port=$2
    local directory=$3
    local command=$4
    
    echo "🚀 Starting $name on port $port..."
    cd "$directory"
    $command > "/tmp/$name.log" 2>&1 &
    echo "   PID: $!"
    cd - > /dev/null
}

# Start Upscaling Backend
start_backend "Upscaling" 5001 "denoiser-backened/DEnoiser/backend" \
    "FLASK_RUN_PORT=5001 python app.py"

# Wait a bit
sleep 2

# Start Frame Interpolation Backend
start_backend "Frame Interpolation" 5002 "frame-backend" \
    "FLASK_RUN_PORT=5002 python app.py"

# Wait a bit
sleep 2

# Start Low-light Backend
start_backend "Low-light" 5003 "lowlight-backend/lowlight/backend" \
    "FLASK_RUN_PORT=5003 python app.py"

# Wait a bit
sleep 2

# Start Deblur Backend
start_backend "Deblur" 8000 "deblur-backend" \
    "python app.py"

echo ""
echo "========================================="
echo "✅ All backends started!"
echo "========================================="
echo ""
echo "📊 Service URLs:"
echo "  • Upscaling:     http://localhost:5001"
echo "  • Interpolation: http://localhost:5002"
echo "  • Low-light:     http://localhost:5003"
echo "  • Deblur API:    http://localhost:8000"
echo ""
echo "📝 Logs location:"
echo "  /tmp/Upscaling.log"
echo "  /tmp/Frame Interpolation.log"
echo "  /tmp/Low-light.log"
echo "  /tmp/Deblur.log"
echo ""
echo "🛑 To stop all backends:"
echo "  pkill -f 'python app.py'"
echo ""
