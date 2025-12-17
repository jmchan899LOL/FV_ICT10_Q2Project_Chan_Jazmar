from pyscript import display
from js import document

def general_weighted_average(e):
    # Step 1: Clear previous results
    document.getElementById("student_info").innerText = ""
    document.getElementById("summary").innerHTML = ""  # note: using innerHTML for ul
    document.getElementById("output").innerText = ""
    
    # Step 2: Get inputs from HTML
    first_name = document.getElementById("first_name").value
    last_name = document.getElementById("last_name").value
    
    science = float(document.getElementById("science").value)
    math = float(document.getElementById("math").value)
    english = float(document.getElementById("english").value)
    filipino = float(document.getElementById("filipino").value)
    ict = float(document.getElementById("ict").value)
    pe = float(document.getElementById("pe").value)
    
    # Step 3: Assign subject weights / hours
    weights = {
        "Science": 5,
        "Math": 5,
        "English": 5,
        "Filipino": 3,
        "ICT": 2,
        "PE": 1
    }
    
    # Step 4: Compute weighted average
    weighted_sum = (
        science * weights["Science"] +
        math * weights["Math"] +
        english * weights["English"] +
        filipino * weights["Filipino"] +
        ict * weights["ICT"] +
        pe * weights["PE"]
    )
    total_units = sum(weights.values())
    gwa = weighted_sum / total_units
    
    # Step 5: Display results
    subjects = ["Science", "Math", "English", "Filipino", "ICT", "PE"]
    grades = [science, math, english, filipino, ict, pe]
    
    # Create bullet list for summary
    summary_html = "<ul>"
    for i in range(len(subjects)):
        summary_html += f"<li>{subjects[i]} ({weights[subjects[i]]} hrs): {grades[i]:.0f}</li>"
    summary_html += "</ul>"
    
    display(f"Name: {first_name} {last_name}", target="student_info")
    display(summary_html, target="summary")
    display(f"Your general weighted average is {gwa:.2f}", target="output")

# --------------------------
# Wait for DOM elements to exist before attaching listener
def setup_listener():
    compute_button = document.getElementById("computeBtn")
    if compute_button is not None:
        compute_button.addEventListener("click", general_weighted_average)
    else:
        # If button not ready yet, try again shortly
        from js import setTimeout
        setTimeout(setup_listener, 100)  # try again in 100ms

setup_listener()




