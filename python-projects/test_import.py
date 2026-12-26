try:
    import tk
    import pytube
    print("✅ tk imported successfully!")
    print("✅ pytube imported successfully!")

except ImportError as e:
    print(f"❌ Failed to import pytube: {e}")
    print(f"❌ Failed to import tk: {e}")