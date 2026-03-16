from js import document

def eligibility(event=None):

    registered = document.getElementById("register").value
    medical = document.getElementById("medicalshibal").value
    grade = int(document.getElementById("gradelevel").value)
    section = document.getElementById("section").value

    result = document.getElementById("result")

    team = ""
    message = ""

    if registered == "yes" and medical == "yes" and grade >= 7 and grade <= 12:

        if (grade == 8 and section == "Emerald") or (grade == 9 and section == "Emerald") or (grade == 11 and section == "Amorsolo"):
            team = "RED BULLDOGS!❤️🐶"

        elif (grade == 8 and section == "Ruby") or (grade == 9 and section == "Ruby") or (grade == 11 and section == "Luna"):
            team = "BLUE BEARS!🩵🐻"

        elif (grade == 7 and section == "Emerald") or (grade == 10 and section == "Emerald"):
            team = "GREEN HORNETS!💚🐝"

        elif (grade == 7 and section == "Ruby") or (grade == 10 and section == "Ruby"):
            team = "YELLOW TIGERS!💛🐅"

        if team != "":
            message = "Congratulations! You can now join the Intramurals! YOU ARE TEAM " + team + ""
        else:
            message = "You can join but your team isn't valid."

    else:

        if registered != "yes":
            message = "You need to register online first."

        elif medical != "yes":
            message = "You need medical clearance."

        else:
            message = "You cannot join."

    result.innerHTML = message