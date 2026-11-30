# merge them and remove duplicates, 
# keeping the original order.

contact_number1 = ["Rahim", "Karim", "Sadia", "Nabil"]
contact_number2 = ["Karim", "Sadia", "Nabil", "Rafiq"]

merged_contacts = contact_number1 + contact_number2
print("Merged contact numbers with duplicates:", merged_contacts)
unique_contacts = []
for contact in merged_contacts:
    if contact not in unique_contacts:
        unique_contacts.append(contact)

print("Unique contact numbers:", unique_contacts)
