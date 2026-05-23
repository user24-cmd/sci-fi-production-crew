import subprocess
import sys

def install_package(package):
    print(f"Installing {package}...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"Successfully installed {package}\n")
    except subprocess.CalledProcessError as e:
        print(f"Failed to install {package}. Error: {e}")
        sys.exit(1)

def main():
    print("==================================================")
    print("Sci-Fi Production Crew - Environment Setup")
    print("==================================================")
    
    required_packages = ["google-genai", "pydantic", "flask"]
    
    for package in required_packages:
        install_package(package)
        
    print("Environment setup completed successfully!")

if __name__ == "__main__":
    main()
