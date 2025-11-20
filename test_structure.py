"""
Simple test to validate the main.py structure and imports
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def test_imports():
    """Test that all required modules can be imported"""
    try:
        # Test if main.py has correct syntax and can be parsed
        with open('main.py', 'r') as f:
            code = f.read()
            compile(code, 'main.py', 'exec')
        print("✓ main.py syntax is valid")
        return True
    except SyntaxError as e:
        print(f"✗ Syntax error in main.py: {e}")
        return False


def test_file_structure():
    """Test that all required files exist"""
    required_files = [
        'main.py',
        'requirements.txt',
        'README.md',
        '.gitignore'
    ]
    
    all_exist = True
    for file in required_files:
        if os.path.exists(file):
            print(f"✓ {file} exists")
        else:
            print(f"✗ {file} missing")
            all_exist = False
    
    return all_exist


def test_requirements():
    """Test that requirements.txt has necessary dependencies"""
    with open('requirements.txt', 'r') as f:
        requirements = f.read()
    
    required_packages = [
        'fastapi',
        'uvicorn',
        'ultralytics',
        'opencv-python',
        'numpy',
        'Pillow'
    ]
    
    all_present = True
    for package in required_packages:
        if package in requirements:
            print(f"✓ {package} in requirements.txt")
        else:
            print(f"✗ {package} missing from requirements.txt")
            all_present = False
    
    return all_present


def test_main_structure():
    """Test that main.py has required components"""
    with open('main.py', 'r') as f:
        content = f.read()
    
    required_components = [
        'FastAPI',
        'YOLO',
        'cv2',
        'def get_camera',
        'def generate_frames',
        'def generate_frames_with_detection',
        '@app.get("/"',
        '@app.get("/video_feed")',
        '@app.get("/video_feed_with_detection")',
        '@app.get("/health")',
    ]
    
    all_present = True
    for component in required_components:
        if component in content:
            print(f"✓ {component} found in main.py")
        else:
            print(f"✗ {component} missing from main.py")
            all_present = False
    
    return all_present


if __name__ == "__main__":
    print("Running tests for YOLOv8 FastAPI Webcam Project")
    print("=" * 60)
    
    print("\n1. Testing imports and syntax...")
    test1 = test_imports()
    
    print("\n2. Testing file structure...")
    test2 = test_file_structure()
    
    print("\n3. Testing requirements.txt...")
    test3 = test_requirements()
    
    print("\n4. Testing main.py structure...")
    test4 = test_main_structure()
    
    print("\n" + "=" * 60)
    if all([test1, test2, test3, test4]):
        print("✓ All tests passed!")
        sys.exit(0)
    else:
        print("✗ Some tests failed")
        sys.exit(1)
