def check_photo(photo_uploaded):
    if photo_uploaded:
        print("Photo attached ✓")
    else:
        print("No photo - please upload one")

# Function calls
check_photo(True)
check_photo(False)
