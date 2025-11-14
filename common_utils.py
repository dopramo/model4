"""
Common utilities for all AI model backends
Provides PSNR, SSIM calculations, and shared functionality
"""

import cv2
import numpy as np
from skimage.metrics import structural_similarity as ssim
from skimage.metrics import peak_signal_noise_ratio as psnr
import time
from typing import Dict, Callable, Optional


def calculate_psnr(original: np.ndarray, enhanced: np.ndarray) -> float:
    """
    Calculate Peak Signal-to-Noise Ratio between two images
    
    Args:
        original: Original image (numpy array)
        enhanced: Enhanced image (numpy array)
    
    Returns:
        PSNR value in dB
    """
    try:
        # Ensure images are same size
        if original.shape != enhanced.shape:
            enhanced = cv2.resize(enhanced, (original.shape[1], original.shape[0]))
        
        # Convert to float32 for accurate calculation
        original = original.astype(np.float32)
        enhanced = enhanced.astype(np.float32)
        
        return float(psnr(original, enhanced, data_range=255.0))
    except Exception as e:
        print(f"Error calculating PSNR: {e}")
        return 0.0


def calculate_ssim(original: np.ndarray, enhanced: np.ndarray) -> float:
    """
    Calculate Structural Similarity Index between two images
    
    Args:
        original: Original image (numpy array)
        enhanced: Enhanced image (numpy array)
    
    Returns:
        SSIM value (0-1)
    """
    try:
        # Ensure images are same size
        if original.shape != enhanced.shape:
            enhanced = cv2.resize(enhanced, (original.shape[1], original.shape[0]))
        
        # Convert to grayscale if color
        if len(original.shape) == 3:
            original_gray = cv2.cvtColor(original, cv2.COLOR_BGR2GRAY)
            enhanced_gray = cv2.cvtColor(enhanced, cv2.COLOR_BGR2GRAY)
        else:
            original_gray = original
            enhanced_gray = enhanced
        
        # Convert to float32
        original_gray = original_gray.astype(np.float32)
        enhanced_gray = enhanced_gray.astype(np.float32)
        
        return float(ssim(original_gray, enhanced_gray, data_range=255.0))
    except Exception as e:
        print(f"Error calculating SSIM: {e}")
        return 0.0


def calculate_video_metrics(input_video_path: str, output_video_path: str, 
                           sample_frames: int = 10) -> Dict[str, float]:
    """
    Calculate average PSNR and SSIM for a video
    
    Args:
        input_video_path: Path to original video
        output_video_path: Path to enhanced video
        sample_frames: Number of frames to sample for metrics (default: 10)
    
    Returns:
        Dictionary with average PSNR and SSIM values
    """
    try:
        cap_input = cv2.VideoCapture(input_video_path)
        cap_output = cv2.VideoCapture(output_video_path)
        
        if not cap_input.isOpened() or not cap_output.isOpened():
            return {'psnr': 0.0, 'ssim': 0.0, 'error': 'Could not open videos'}
        
        total_frames = int(cap_input.get(cv2.CAP_PROP_FRAME_COUNT))
        
        # Sample frames evenly throughout the video
        if total_frames <= sample_frames:
            frame_indices = list(range(total_frames))
        else:
            step = total_frames // sample_frames
            frame_indices = [i * step for i in range(sample_frames)]
        
        psnr_values = []
        ssim_values = []
        
        for frame_idx in frame_indices:
            # Seek to frame
            cap_input.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)
            cap_output.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)
            
            ret_input, frame_input = cap_input.read()
            ret_output, frame_output = cap_output.read()
            
            if ret_input and ret_output:
                psnr_val = calculate_psnr(frame_input, frame_output)
                ssim_val = calculate_ssim(frame_input, frame_output)
                
                if psnr_val > 0:
                    psnr_values.append(psnr_val)
                if ssim_val > 0:
                    ssim_values.append(ssim_val)
        
        cap_input.release()
        cap_output.release()
        
        return {
            'psnr': round(np.mean(psnr_values), 2) if psnr_values else 0.0,
            'ssim': round(np.mean(ssim_values), 4) if ssim_values else 0.0,
            'frames_analyzed': len(psnr_values)
        }
        
    except Exception as e:
        print(f"Error calculating video metrics: {e}")
        return {'psnr': 0.0, 'ssim': 0.0, 'error': str(e)}


def create_side_by_side_comparison(original_path: str, enhanced_path: str, 
                                   output_path: str, 
                                   progress_callback: Optional[Callable] = None) -> bool:
    """
    Create a side-by-side comparison video
    
    Args:
        original_path: Path to original video
        enhanced_path: Path to enhanced video
        output_path: Path to save comparison video
        progress_callback: Optional callback function(current, total)
    
    Returns:
        True if successful, False otherwise
    """
    try:
        cap_original = cv2.VideoCapture(original_path)
        cap_enhanced = cv2.VideoCapture(enhanced_path)
        
        if not cap_original.isOpened() or not cap_enhanced.isOpened():
            return False
        
        # Get video properties
        fps = cap_original.get(cv2.CAP_PROP_FPS)
        width = int(cap_original.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap_original.get(cv2.CAP_PROP_FRAME_HEIGHT))
        total_frames = int(cap_original.get(cv2.CAP_PROP_FRAME_COUNT))
        
        # Create video writer for side-by-side (double width)
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(output_path, fourcc, fps, (width * 2, height))
        
        frame_count = 0
        
        while True:
            ret1, frame1 = cap_original.read()
            ret2, frame2 = cap_enhanced.read()
            
            if not ret1 or not ret2:
                break
            
            # Resize if needed
            if frame2.shape != frame1.shape:
                frame2 = cv2.resize(frame2, (frame1.shape[1], frame1.shape[0]))
            
            # Add labels
            cv2.putText(frame1, 'Original', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 
                       1, (255, 255, 255), 2)
            cv2.putText(frame2, 'Enhanced', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 
                       1, (255, 255, 255), 2)
            
            # Concatenate horizontally
            combined = np.hstack((frame1, frame2))
            out.write(combined)
            
            frame_count += 1
            if progress_callback and total_frames > 0:
                progress_callback(frame_count, total_frames)
        
        cap_original.release()
        cap_enhanced.release()
        out.release()
        
        return True
        
    except Exception as e:
        print(f"Error creating comparison video: {e}")
        return False


class ProcessingTimer:
    """Simple timer for tracking processing time"""
    
    def __init__(self):
        self.start_time = None
        self.end_time = None
    
    def start(self):
        """Start the timer"""
        self.start_time = time.time()
    
    def stop(self):
        """Stop the timer"""
        self.end_time = time.time()
    
    def elapsed(self) -> float:
        """Get elapsed time in seconds"""
        if self.start_time is None:
            return 0.0
        end = self.end_time if self.end_time else time.time()
        return end - self.start_time
    
    def elapsed_str(self) -> str:
        """Get formatted elapsed time string"""
        elapsed = self.elapsed()
        mins = int(elapsed // 60)
        secs = int(elapsed % 60)
        if mins > 0:
            return f"{mins}m {secs}s"
        else:
            return f"{secs}s"


def get_video_info(video_path: str) -> Dict:
    """
    Get basic video information
    
    Args:
        video_path: Path to video file
    
    Returns:
        Dictionary with video properties
    """
    try:
        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            return {}
        
        info = {
            'width': int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
            'height': int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)),
            'fps': round(cap.get(cv2.CAP_PROP_FPS), 2),
            'frame_count': int(cap.get(cv2.CAP_PROP_FRAME_COUNT)),
            'duration_seconds': round(cap.get(cv2.CAP_PROP_FRAME_COUNT) / cap.get(cv2.CAP_PROP_FPS), 2)
        }
        
        cap.release()
        return info
        
    except Exception as e:
        print(f"Error getting video info: {e}")
        return {}
