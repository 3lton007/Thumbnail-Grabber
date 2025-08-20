import cv2
import os
import random
import argparse

def extract_random_frames(video_path, output_dir="extracted_frames", num_frames=10):
    """
    Extract random frames from a video and save as JPEG images.
    
    Args:
        video_path (str): Path to the input video file
        output_dir (str): Directory to save extracted frames
        num_frames (int): Number of frames to extract
    """
    
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    # Open video file
    cap = cv2.VideoCapture(video_path)
    
    if not cap.isOpened():
        print(f"Error: Could not open video file {video_path}")
        return
    
    # Get total number of frames in the video
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    fps = cap.get(cv2.CAP_PROP_FPS)
    duration = total_frames / fps
    
    print(f"Video info:")
    print(f"  Total frames: {total_frames}")
    print(f"  FPS: {fps:.2f}")
    print(f"  Duration: {duration:.2f} seconds")
    
    if total_frames <= 0:
        print("Error: Video has no frames")
        return
    
    # Generate random frame numbers
    if num_frames > total_frames:
        print(f"Warning: Requested {num_frames} frames but video only has {total_frames} frames")
        num_frames = total_frames
    
    random_frames = sorted(random.sample(range(total_frames), num_frames))
    print(f"\nExtracting {num_frames} random frames...")
    
    # Extract frames
    extracted_count = 0
    
    for i, frame_num in enumerate(random_frames):
        # Set video position to the random frame
        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_num)
        
        # Read the frame
        ret, frame = cap.read()
        
        if ret:
            # Calculate timestamp
            timestamp = frame_num / fps
            
            # Create filename with frame number and timestamp
            filename = f"frame_{frame_num:06d}_t{timestamp:.2f}s.jpg"
            output_path = os.path.join(output_dir, filename)
            
            # Save frame as JPEG
            cv2.imwrite(output_path, frame, [cv2.IMWRITE_JPEG_QUALITY, 95])
            
            extracted_count += 1
            print(f"  Extracted frame {i+1}/{num_frames}: {filename}")
        else:
            print(f"  Warning: Could not read frame {frame_num}")
    
    # Clean up
    cap.release()
    
    print(f"\nSuccessfully extracted {extracted_count} frames to '{output_dir}' directory")

def main():
    parser = argparse.ArgumentParser(description="Extract random frames from a video")
    parser.add_argument("video_path", help="Path to the input video file")
    parser.add_argument("-o", "--output", default="extracted_frames", 
                       help="Output directory for extracted frames (default: extracted_frames)")
    parser.add_argument("-n", "--num_frames", type=int, default=10,
                       help="Number of frames to extract (default: 10)")
    
    args = parser.parse_args()
    
    # Check if video file exists
    if not os.path.exists(args.video_path):
        print(f"Error: Video file '{args.video_path}' does not exist")
        return
    
    # Extract frames
    extract_random_frames(args.video_path, args.output, args.num_frames)

if __name__ == "__main__":
    main()

# Example usage (uncomment to test directly):
# extract_random_frames("sample_video.mp4", "output_frames", 10)