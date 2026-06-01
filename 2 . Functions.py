def show_welcome():
    print("Welcome to PublicVoice!")
    print("Report your local issues here.")

show_welcome()



def show_report(name, location, issue):
    print("---- Issue Report ----")
    print(f"Reporter : {name}")
    print(f"Location : {location}")
    print(f"Issue    : {issue}")
    print("----------------------")

show_report("Mohamed Asfaaq S", "Vedaranyam", "Damaged Road")
show_report("Assu","Thopputhurai","Lack of water consumption")




def show_report(name, location, issue="Unknown Issue"):
    print(f"{name} from {location}: {issue}")

show_report("Karthi", "Madurai")                         # uses default
show_report("gokul",  "Salem", "Broken Streetlight")    # overrides default



def create_report_id(name, city):
    report_id = name[:3].upper() + "_" + city[:3].upper()
    return report_id

id1 = create_report_id("Mohamed Asfaaq S", "Nagapattinam")
id2 = create_report_id("Assu",      "Vedaranyam")
print(id1)   # Moh_CHE
print(id2)   # Ass_COI




def validate_report(name, location, issue):
    if name == "" or location == "" or issue == "":
        print("Error: All fields are required!")
        return False
    print("Report is valid. Submitting...")
    return True

validate_report("Mohamed", "Nagapattinam", "Damaged Road")  # valid
validate_report("",     "Chennai", "Water consumption")    # invalid




def check_photo(photo_uploaded):
    if photo_uploaded:
        print("Photo attached ✓")
    else:
        print("No photo - please upload one")

# Function calls
check_photo(True)
check_photo(False)




