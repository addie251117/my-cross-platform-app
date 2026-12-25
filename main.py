import platform

def main():
    print("========================================")
    print("Hello from the Cloud Build Pipeline!")
    print(f"Running on OS: {platform.system()} {platform.release()}")
    print("========================================")
    input("Press Enter to exit...")

if __name__ == "__main__":
    main()
