# Store details of a civic issue report
reporter_name = "Mohamed Asfaaq S"
location      = "Vedaranyam, Nagapattinam"
issue_type    = "Damaged Road"
is_submitted  = False

print(reporter_name)
print(location)
print(issue_type)
print(is_submitted)



reporter_name = "Mohamed Asfaaq S"

print(reporter_name)                        # plain
print("Reporter:", reporter_name)           # with label
print(f"Reported by: {reporter_name}")       # f-string (modern)




location = "Anna Nagar, Chennai"
print("Before:", location)

location = "Thopputhurai, Nagapattinam"
print("After: ", location)




temp_draft = "Work in progress..."
print(temp_draft)

del temp_draft
# print(temp_draft)  →  NameError: name not defined
print("Draft deleted.")




name, city, issue = "Assu", "Coimbatore", "Lack of water consumption"
print(f"{name} from {city} reported: {issue}")
