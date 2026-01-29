from pyscript import document, display

def submit_form(e):
    confirmation = document.querySelector('input[name="reg"]').value
    clearance = document.querySelector('input[name="med"]').value
    section = document.querySelector('input[name="section"]').value
    grade_level = document.querySelector('input[name="grade"]').value

    if confirmation != 'confirmationInput':
        document.getElementById("output").innerText = "You haven't registered yet, Ask you PE Teacher on how to register."
    elif clearance != 'medicalClearanceYes':
        document.getElementById("output").innerText = "You haven't submitted your medical clearance, Ask the clinic for assistance."
    elif section == 'emerald' and clearance == 'medicalClearanceYes' and confirmation == 'confirmationInput' or grade_level == '7' or grade_level == '8' or grade_level == '9' or grade_level == '10':
        document.getElementById("output").innerText = "Congrats! You are in Red Bulldogs for Intrams 2026."
    elif section == 'ruby' and clearance == 'medicalClearanceYes' and confirmation == 'confirmationInput' or grade_level == '7' or grade_level == '8' or grade_level == '9' or grade_level == '10':
        document.getElementById("output").innerText = "Congrats! You are in Green Hornets for Intrams 2026."
    elif section == 'sapphire' and clearance == 'medicalClearanceYes' and confirmation == 'confirmationInput' or grade_level == '7' or grade_level == '8' or grade_level == '9' or grade_level == '10':
        document.getElementById("output").innerText = "Congrats! You are in Yellow Tigers for Intrams 2026."
    elif section == 'topaz' and clearance == 'medicalClearanceYes' and confirmation == 'confirmationInput' or grade_level == '7' or grade_level == '8' or grade_level == '9' or grade_level == '10':
        document.getElementById("output").innerText = "Congrats! You are in Blue Bears for Intrams 2026."
    else:
        document.getElementById("output").innerText = "Invalid section selected."