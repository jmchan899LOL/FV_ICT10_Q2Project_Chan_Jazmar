from pyscript import document, display

# Dictionary containing club information
clubs = {
    "Marching Band": {
        "Moderator": "Mr. Emilio Alumno",
        "Time": "Tuesday & Wednesday 03:00-4:30 PM",
        "Venue": "Band Room",
        "Members": 25
    },
    "Glee Club": {
        "Moderator": "Mr. Denver Martin",
        "Time": "Monday 03:00-05:00 PM",
        "Venue": "High School Music Room",
        "Members": 20
    },
    "Dance Club": {
        "Moderator": "Mr. Alfred Cases",
        "Time": "Tuesday 03:00-05:00 PM",
        "Venue": "Teatro Preciosa",
        "Members": 15
    },
    "Math Club": {
        "Moderator": "Mr. Nicole Gabuya",
        "Time": "Monday 02:30-03:00 PM",
        "Venue": "Room 404",
        "Members": 10
    },
    "Science Club": {
        "Moderator": "Ms. Jameelyn Maramag",
        "Time": "Tuesday 03:00-04:00 PM",
        "Venue": "Room 404",
        "Members": 12
    },
    "Communications Arts Club": {
        "Moderator": "Ms. Yannis Fernandez",
        "Time": "Wednesday & Friday 03:00-04:00 PM",
        "Venue": "Room 406",
        "Members": 18
    },
    "COCC": {
        "Moderator": "SSgt. Jemima David PA (Res)",
        "Time": "Wednesday 02:30-04:30 PM",
        "Venue": "Quadrangle/Teatro Preciosa",
        "Members": 30
    },
    "Social Science Club": {
        "Moderator": "Mr. Roberto Lim",
        "Time": "Tuesday 03:00-04:00 PM",
        "Venue": "Room 409",
        "Members": 14
    },
    "Volleyball Varsity": {
        "Moderator": "Mr. Adrian Ruiz",
        "Time": "Wednesday 03:00-04:00 PM",
        "Venue": "Quadrangle",
        "Members": 12
    },
    "Basketball Varsity": {
        "Moderator": "Mr. Adrian Ruiz",
        "Time": "Monday 03:00-04:00 PM",
        "Venue": "Quadrangle",
        "Members": 12
    }
}
#this function is triggered when the user selects a club from the dropdown
def show_club_info(e):
    selected = document.getElementById("club_select").value # get the selected club
    if selected in clubs: # check if the selected club exists in the dictionary
        info = clubs[selected] # retrieve club information
        summary = f"""
Club: {selected}
Moderator: {info['Moderator']}
Meeting Time: {info['Time']}
Venue: {info['Venue']}
Number of Members: {info['Members']}
"""
# the summary variable now contains the formatted club information
# display the club information in the output area
        display(summary, target="output")
    else:
        display("Club not found.", target="output")
# else case handles invalid selections